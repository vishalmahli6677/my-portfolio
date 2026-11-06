
"use client";

import { useState } from "react";
import { motion } from "framer-motion";

type SentimentResult = {
  sentiment: string;
  confidence?: number;
};

export default function ProjectLab() {
  const [review, setReview] = useState("");
  const [result, setResult] = useState<SentimentResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzeSentiment = async () => {
    if (!review.trim()) return;

    setLoading(true);
    setResult(null);
    setError("");

    try {
      const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ review: review }),
      });

      if (!response.ok) {
        throw new Error("Unable to analyze sentiment.");
      }

      const data = await response.json();

      setResult({
        sentiment: data.sentiment ?? data.prediction,
        confidence: data.confidence,
      });
    } catch {
      setError(
        "Could not connect to the AI server. Make sure your Python backend is running."
      );
    } finally {
      setLoading(false);
    }
  };

  const sentimentColor =
    result?.sentiment?.toLowerCase() === "positive"
      ? "text-green-400"
      : result?.sentiment?.toLowerCase() === "negative"
      ? "text-red-400"
      : "text-yellow-400";

  return (
    <section id="ai-lab" className="px-6 py-28">
      <div className="mx-auto max-w-4xl">

        <div className="mb-12 text-center">
          <p className="mb-3 text-sm font-semibold uppercase tracking-[0.3em] text-cyan-400">
            Interactive ML Project
          </p>

          <h2 className="text-4xl font-bold md:text-5xl">
            AI Sentiment{" "}
            <span className="bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
              Analyzer
            </span>
          </h2>

          <p className="mt-5 text-gray-400">
            Experience my Machine Learning model in action.
            Enter a sentence and let AI understand its sentiment.
          </p>
        </div>

        <motion.div
          initial={{ opacity: 0, y: 25 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="rounded-3xl border border-cyan-400/20 bg-white/[0.03] p-6 shadow-2xl shadow-cyan-950/20 backdrop-blur-xl md:p-10"
        >
          <label className="mb-4 block text-sm font-medium text-gray-300">
            Enter your text
          </label>

          <textarea
            value={review}
            onChange={(e) => setReview(e.target.value)}
            placeholder="Example: The experience was absolutely amazing..."
            rows={5}
            className="w-full resize-none rounded-xl border border-white/10 bg-[#080e20] p-5 text-white outline-none transition placeholder:text-gray-600 focus:border-cyan-400"
          />

          <button
            onClick={analyzeSentiment}
            disabled={loading || !review.trim()}
            className="mt-5 w-full rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 px-6 py-4 font-semibold text-white transition hover:scale-[1.01] disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? "Analyzing..." : "Analyze Sentiment →"}
          </button>

          {error && (
            <p className="mt-5 text-center text-sm text-red-400">
              {error}
            </p>
          )}

          {result && (
            <motion.div
              initial={{ opacity: 0, y: 15 }}
              animate={{ opacity: 1, y: 0 }}
              className="mt-8 rounded-2xl border border-white/10 bg-[#080e20] p-6 text-center"
            >
              <p className="text-sm uppercase tracking-widest text-gray-400">
                Prediction Result
              </p>

              <h3 className={`mt-4 text-4xl font-bold ${sentimentColor}`}>
                {result.sentiment}
              </h3>

              {result.confidence !== undefined && (
                <p className="mt-3 text-gray-400">
                  Confidence: {(result.confidence * 100).toFixed(2)}%
                </p>
              )}
            </motion.div>
          )}
        </motion.div>
      </div>
    </section>
  );
}
