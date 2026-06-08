'use client';

import Router from "./router";

export default function Home() {
  return (
    /*<div className="flex items-center justify-center min-h-screen bg-gradient-to-br from-blue-600 to-purple-600">
      <div className="text-center">
        <h1 className="text-5xl font-bold text-white mb-4">
          Creator Commerce Platform
        </h1>
        <p className="text-xl text-blue-100 mb-8">
          Livestream digital goods marketplace
        </p>
        <div className="space-x-4">
          <button className="bg-white text-blue-600 px-6 py-2 rounded-lg font-semibold hover:bg-gray-100">
            For Creators
          </button>
          <button className="bg-transparent border-2 border-white text-white px-6 py-2 rounded-lg font-semibold hover:bg-white hover:text-blue-600">
            For Viewers
          </button>
        </div>
      </div>
    </div>*/
    <Router />
  );
}
