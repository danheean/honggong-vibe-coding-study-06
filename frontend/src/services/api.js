import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

/**
 * PDF 파일을 업로드하고 AI 요약을 생성합니다.
 * @param {File} file - 업로드할 PDF 파일
 * @returns {Promise<{success: boolean, data?: object, error?: string}>}
 */
export const summarizePDF = async (file) => {
  const formData = new FormData();
  formData.append('file', file);

  try {
    const response = await axios.post(`${API_BASE_URL}/api/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      timeout: 60000, // 60초 타임아웃
    });

    return {
      success: true,
      data: response.data,
    };
  } catch (error) {
    // 에러 메시지 한글화
    let errorMessage = '요약 생성에 실패했습니다.';

    if (error.code === 'ECONNABORTED') {
      errorMessage = '요청 시간이 초과되었습니다. 다시 시도해주세요.';
    } else if (error.response) {
      // 서버 응답이 있는 경우
      const status = error.response.status;
      const detail = error.response.data?.detail || '';

      switch (status) {
        case 400:
          errorMessage = detail || 'PDF 파일만 업로드 가능합니다.';
          break;
        case 413:
          errorMessage = '파일 크기는 20MB 이하여야 합니다.';
          break;
        case 422:
          errorMessage = detail || 'PDF 파일을 처리할 수 없습니다.';
          break;
        case 500:
          errorMessage = '서버 오류가 발생했습니다. 잠시 후 다시 시도해주세요.';
          break;
        default:
          errorMessage = detail || errorMessage;
      }
    } else if (error.request) {
      // 요청은 보냈지만 응답이 없는 경우
      errorMessage = '서버에 연결할 수 없습니다. 네트워크 연결을 확인해주세요.';
    }

    return {
      success: false,
      error: errorMessage,
    };
  }
};

/**
 * 서버 상태를 확인합니다.
 * @returns {Promise<object|null>}
 */
export const checkHealth = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/health`);
    return response.data;
  } catch (error) {
    console.error('Health check failed:', error);
    return null;
  }
};
