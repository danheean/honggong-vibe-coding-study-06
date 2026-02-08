import React, { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';

const FileUpload = ({ onFileSelect, isLoading }) => {
  const onDrop = useCallback((acceptedFiles, rejectedFiles) => {
    if (rejectedFiles.length > 0) {
      const error = rejectedFiles[0].errors[0];
      if (error.code === 'file-too-large') {
        alert('파일 크기는 20MB 이하여야 합니다.');
      } else if (error.code === 'file-invalid-type') {
        alert('PDF 파일만 업로드 가능합니다.');
      }
      return;
    }

    if (acceptedFiles.length > 0) {
      onFileSelect(acceptedFiles[0]);
    }
  }, [onFileSelect]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf']
    },
    maxFiles: 1,
    maxSize: 20 * 1024 * 1024, // 20MB
    disabled: isLoading,
  });

  return (
    <div
      {...getRootProps()}
      className={`
        border-2 border-dashed rounded-xl p-12 text-center cursor-pointer
        transition-all duration-200
        ${isDragActive
          ? 'border-blue-500 bg-blue-50'
          : 'border-gray-300 hover:border-blue-400 hover:bg-gray-50'
        }
        ${isLoading ? 'opacity-50 cursor-not-allowed' : ''}
      `}
      role="button"
      tabIndex={0}
      aria-label="PDF 파일 업로드 영역"
    >
      <input {...getInputProps()} aria-label="파일 선택" />

      <div className="flex flex-col items-center gap-4">
        {/* Upload Icon */}
        <svg
          className="w-16 h-16 text-blue-500"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
          aria-hidden="true"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={2}
            d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
          />
        </svg>

        {isDragActive ? (
          <p className="text-lg font-medium text-blue-600">
            파일을 여기에 놓으세요
          </p>
        ) : (
          <>
            <p className="text-lg font-medium text-gray-700">
              PDF 파일을 드래그하거나 클릭하여 업로드하세요
            </p>
            <p className="text-sm text-gray-500">
              최대 20MB까지 업로드 가능합니다
            </p>
          </>
        )}
      </div>
    </div>
  );
};

export default FileUpload;
