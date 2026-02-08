import React, { useState } from 'react';
import FileUpload from './components/FileUpload';
import SummaryResult from './components/SummaryResult';
import LoadingSpinner from './components/LoadingSpinner';
import ErrorMessage from './components/ErrorMessage';
import { summarizePDF } from './services/api';

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleFileSelect = async (selectedFile) => {
    setFile(selectedFile);
    setError(null);
    setLoading(true);

    const response = await summarizePDF(selectedFile);

    setLoading(false);

    if (response.success) {
      setResult(response.data);
    } else {
      setError(response.error);
    }
  };

  const handleReset = () => {
    setFile(null);
    setResult(null);
    setError(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-50">
      {/* 헤더 */}
      <header className="bg-white shadow-sm">
        <div className="max-w-4xl mx-auto px-4 py-6">
          <div className="flex items-center gap-3">
            {/* Logo Icon */}
            <div className="bg-blue-600 p-2 rounded-lg">
              <svg
                className="w-8 h-8 text-white"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                />
              </svg>
            </div>

            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                AI PDF 요약 서비스
              </h1>
              <p className="mt-1 text-gray-600">
                PDF 문서를 업로드하면 AI가 핵심 내용을 요약해드립니다
              </p>
            </div>
          </div>
        </div>
      </header>

      {/* 메인 컨텐츠 */}
      <main className="max-w-4xl mx-auto px-4 py-12">
        {loading ? (
          <LoadingSpinner />
        ) : result ? (
          <SummaryResult result={result} onReset={handleReset} />
        ) : (
          <>
            <FileUpload onFileSelect={handleFileSelect} isLoading={loading} />
            {error && <ErrorMessage message={error} onDismiss={() => setError(null)} />}
          </>
        )}
      </main>

      {/* 푸터 */}
      <footer className="mt-16 py-8 text-center text-sm text-gray-500 border-t border-gray-200">
        <div className="max-w-4xl mx-auto px-4">
          <p className="mb-2">study-06 • AI PDF 요약 서비스 v1.0</p>
          <p className="text-xs text-gray-400">
            업로드된 파일은 서버에 저장되지 않으며, 요약 완료 후 즉시 삭제됩니다
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
