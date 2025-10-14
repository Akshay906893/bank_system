import React from 'react';

export default function UserCard({ user, onToggle }) {
  const { name, designation, active } = user;

  return (
    <div
      className={`w-full p-6 rounded-lg shadow-md transition-all duration-300 ${
        active ? 'border-2 border-blue-500 bg-white' : 'border border-gray-300 bg-gray-50'
      }`}
    >
      <div className="flex justify-center mb-4">
        <div className="w-20 h-20 rounded-full bg-gray-300 flex items-center justify-center text-xs text-gray-600">
          IMAGE
        </div>
      </div>

      <div className="mb-2 text-sm font-semibold text-center">
        {active ? (
          <span className="text-green-600">✓ ACTIVE</span>
        ) : (
          <span className="text-gray-500">✗ INACTIVE</span>
        )}
      </div>

      <div className="text-lg font-bold text-center text-blue-800">{name}</div>
      <div className="text-sm text-gray-500 text-center mb-4">{designation}</div>

      <div className="flex justify-center mb-4">
        <div className="w-8 h-8 rounded-full bg-gray-400 flex items-center justify-center text-white text-xs">
          SVG
        </div>
      </div>

      <button
        className={`w-full py-2 rounded-md text-sm font-medium transition ${
          active
            ? 'bg-blue-500 text-white hover:bg-blue-600'
            : 'bg-gray-300 text-gray-500 cursor-not-allowed'
        }`}
        disabled={!active}
      >
        Click Here
      </button>

      <button
        onClick={onToggle}
        className="mt-3 text-xs text-blue-600 underline hover:text-blue-800 block mx-auto"
      >
        Toggle Status
      </button>
    </div>
  );
}
