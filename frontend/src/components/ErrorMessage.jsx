import React from 'react';

const ErrorMessage = ({ message, onDismiss }) => {
  return (
    <div
      className="mt-6 bg-red-50 border border-red-200 rounded-lg p-4 flex items-start gap-3"
      role="alert"
      aria-live="assertive"
    >
      {/* Error Icon */}
      <svg
        className="w-6 h-6 text-red-600 flex-shrink-0 mt-0.5"
        fill="none"
        stroke="currentColor"
        viewBox="0 0 24 24"
        aria-hidden="true"
      >
        <path
          strokeLinecap="round"
          strokeLinejoin="round"
          strokeWidth={2}
          d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
        />
      </svg>

      {/* Error Message */}
      <div className="flex-1">
        <h4 className="font-medium text-red-800 mb-1">오류가 발생했습니다</h4>
        <p className="text-sm text-red-700">{message}</p>
      </div>

      {/* Dismiss Button */}
      {onDismiss && (
        <button
          onClick={onDismiss}
          className="text-red-600 hover:text-red-800 transition-colors"
          aria-label="오류 메시지 닫기"
        >
          <svg
            className="w-5 h-5"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M6 18L18 6M6 6l12 12"
            />
          </svg>
        </button>
      )}
    </div>
  );
};

export default ErrorMessage;
