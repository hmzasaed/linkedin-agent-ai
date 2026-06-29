import React from 'react'

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="text-center">
        <h1 className="text-5xl font-bold text-primary mb-4">
          LinkedMind AI
        </h1>
        <p className="text-xl text-gray-600 mb-8">
          Your Personal LinkedIn AI Manager
        </p>
        <div className="space-x-4">
          <a
            href="/login"
            className="inline-block px-8 py-3 bg-primary text-white rounded-lg hover:bg-opacity-90 transition"
          >
            Get Started
          </a>
          <a
            href="#features"
            className="inline-block px-8 py-3 border-2 border-primary text-primary rounded-lg hover:bg-primary hover:text-white transition"
          >
            Learn More
          </a>
        </div>
      </div>
    </main>
  )
}
