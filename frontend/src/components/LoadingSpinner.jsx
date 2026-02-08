import React from 'react';

const LoadingSpinner = () => {
  return (
    <div className="flex flex-col items-center justify-center py-16" role="status" aria-live="polite">
      {/* Spinner */}
      <div className="relative w-24 h-24">
        <div className="absolute top-0 left-0 w-full h-full">
          <div className="w-24 h-24 border-4 border-blue-200 border-t-blue-600 rounded-full animate-spin"></div>
        </div>
      </div>

      {/* Loading Text */}
      <div className="mt-8 text-center">
        <h3 className="text-xl font-semibold text-gray-700 mb-2">
          AI가 문서를 분석하고 있습니다
        </h3>
        <p className="text-sm text-gray-500">
          잠시만 기다려주세요...
        </p>
      </div>

      {/* Progress Steps */}
      <div className="mt-8 space-y-2 text-sm text-gray-600">
        <div className="flex items-center gap-2">
          <div className="w-2 h-2 bg-green-500 rounded-full"></div>
          <span>PDF 업로드 완료</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-2 h-2 bg-green-500 rounded-full"></div>
          <span>텍스트 추출 중...</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-2 h-2 bg-blue-500 rounded-full animate-pulse"></div>
          <span>AI 요약 생성 중...</span>
        </div>
      </div>
    </div>
  );
};

export default LoadingSpinner;
