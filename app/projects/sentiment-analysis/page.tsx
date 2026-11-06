

"use client";

import { useState } from "react";
import Link from "next/link";
import { motion } from "framer-motion";

type Result = {
  sentiment: string;
  review: string;
  model: string;
};

export default function SentimentAnalysisPage() {
  const [review, setReview] = useState("");
  const [result, setResult] = useState<Result | null>(null);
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
        body: JSON.stringify({ review }),
      });

      const data = await response.json();

      if (!response.ok || data.error) {
        throw new Error(data.error || "Prediction failed.");
      }

      setResult(data);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to connect to the AI server."
      );
    } finally {
      setLoading(false);
    }
  };

  const isPositive = result?.sentiment.toLowerCase() === "positive";

  return (
    <main className="relative min-h-screen overflow-hidden bg-[#050816] px-6 py-12 text-white">

      {/* Background Effects */}
      <div className="pointer-events-none fixed inset-0">
        <div className="absolute left-1/4 top-20 h-72 w-72 rounded-full bg-cyan-500/10 blur-[120px]" />
        <div className="absolute bottom-20 right-1/4 h-72 w-72 rounded-full bg-blue-600/10 blur-[120px]" />
      </div>

      <div className="relative z-10 mx-auto max-w-5xl">

        {/* Back Navigation */}
        <Link
          href="/#projects"
          className="inline-flex items-center gap-2 text-sm text-cyan-400 transition hover:text-white"
        >
          ← Back to Portfolio
        </Link>

        {/* Hero Section */}
        <motion.div
          initial={{ opacity: 0, y: 25 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7 }}
          className="mb-12 mt-16 text-center"
        >
          <span className="rounded-full border border-cyan-400/20 bg-cyan-400/10 px-4 py-2 text-xs tracking-widest text-cyan-300">
            MACHINE LEARNING PROJECT
          </span>

          <h1 className="mt-7 text-4xl font-bold sm:text-6xl">
            Sentiment{" "}
            <span className="bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
              Analysis
            </span>
          </h1>

          <p className="mx-auto mt-6 max-w-2xl leading-8 text-gray-400">
            An interactive Natural Language Processing application
            that uses contextual text embeddings and Support Vector
            Machines to classify the sentiment of written text.
          </p>
        </motion.div>

        {/* Project Statistics */}
        <div className="mb-10 grid gap-4 sm:grid-cols-3">
          {[
            ["Embedding Model", "BERT-based"],
            ["Classifier", "SVM"],
            ["Accuracy", "~75%"],
          ].map(([label, value]) => (
            <div
              key={label}
              className="rounded-xl border border-white/10 bg-white/[0.03] p-5 text-center backdrop-blur-xl"
            >
              <p className="text-xs uppercase tracking-wider text-gray-500">
                {label}
              </p>
              <p className="mt-2 text-xl font-bold text-cyan-400">
                {value}
              </p>
            </div>
          ))}
        </div>

        {/* Live Model Demo */}
        <motion.section
          initial={{ opacity: 0, y: 25 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="rounded-3xl border border-cyan-400/20 bg-white/[0.03] p-6 shadow-2xl shadow-cyan-950/20 backdrop-blur-xl sm:p-10"
        >
          <div className="mb-8">
            <p className="text-sm font-semibold uppercase tracking-widest text-cyan-400">
              Live Model Demo
            </p>

            <h2 className="mt-3 text-2xl font-bold sm:text-3xl">
              Test the AI Model
            </h2>

            <p className="mt-3 text-sm leading-7 text-gray-400">
              Enter a review, sentence, or opinion below.
              The trained model will predict its sentiment.
            </p>
          </div>

          <textarea
            value={review}
            onChange={(e) => setReview(e.target.value)}
            placeholder="Example: The movie was fantastic. I really enjoyed every moment!"
            rows={5}
            className="w-full resize-none rounded-2xl border border-white/10 bg-[#080e20] p-5 text-white outline-none transition placeholder:text-gray-600 focus:border-cyan-400"
          />
          

          <div className="mt-5 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
            <p className="text-xs text-gray-500">
              Powered by Sentence Transformers + SVM
            </p>

            <button
              onClick={analyzeSentiment}
              disabled={loading || !review.trim()}
              className="rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 px-8 py-4 font-semibold text-white transition hover:scale-105 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {loading ? "Analyzing..." : "Analyze Sentiment →"}
            </button>
          </div>

          {/* Error Message */}
          {error && (
            <div className="mt-7 rounded-xl border border-red-400/20 bg-red-400/10 p-5 text-sm text-red-300">
              {error}
            </div>
          )}

          {/* Prediction Result */}
          {result && (
            <motion.div
              initial={{ opacity: 0, y: 15 }}
              animate={{ opacity: 1, y: 0 }}
              className="mt-8 rounded-2xl border border-white/10 bg-[#080e20] p-7 text-center"
            >
              <p className="text-xs uppercase tracking-widest text-gray-500">
                Model Prediction
              </p>

              <h3
                className={`mt-5 text-4xl font-bold ${
                  isPositive ? "text-green-400" : "text-red-400"
                }`}
              >
                {result.sentiment}
              </h3>

              <p className="mt-4 text-sm text-gray-400">
                {result.sentiment === "Positive"
                  ? "The model identified a positive sentiment in your text."
                  : "The model identified a negative sentiment in your text."}
              </p>

              <div className="mt-6 border-t border-white/10 pt-5 text-xs text-gray-500">
                Model: {result.model}
              </div>
            </motion.div>
          )}
        </motion.section>

      {/* ML Architecture Pipeline */}
<motion.section
  initial={{ opacity: 0, y: 30 }}
  whileInView={{ opacity: 1, y: 0 }}
  viewport={{ once: true }}
  transition={{ duration: 0.7 }}
  className="mt-20"
>
  <div className="mb-10 text-center">
    <p className="text-sm font-semibold uppercase tracking-[0.3em] text-cyan-400">
      Under The Hood
    </p>

    <h2 className="mt-3 text-3xl font-bold sm:text-4xl">
      ML Architecture
    </h2>

    <p className="mx-auto mt-4 max-w-2xl text-gray-400">
      From raw text to intelligent sentiment prediction,
      here's how the complete pipeline works.
    </p>
  </div>

  <div className="mx-auto max-w-3xl space-y-3">

    {[
      {
        number: "01",
        title: "User Text Input",
        description: "A review or sentence is submitted for analysis.",
        technology: "Raw Text",
      },
      {
        number: "02",
        title: "Sentence Transformer",
        description: "The all-MiniLM-L6-v2 model converts text into contextual embeddings.",
        technology: "BERT-based Encoder",
      },
      {
        number: "03",
        title: "Numerical Embeddings",
        description: "The generated embedding represents the semantic information of the input.",
        technology: "Vector Representation",
      },
      {
        number: "04",
        title: "SVM Classification",
        description: "The trained Support Vector Machine classifies the embedding.",
        technology: "Scikit-learn",
      },
      {
        number: "05",
        title: "Sentiment Prediction",
        description: "The predicted sentiment is returned to the frontend through FastAPI.",
        technology: "Positive / Negative",
      },
    ].map((step, index) => (
      <div key={step.number}>
        <motion.div
          whileHover={{ scale: 1.02, x: 5 }}
          className="flex flex-col gap-4 rounded-2xl border border-cyan-400/20 bg-white/[0.03] p-5 transition hover:border-cyan-400/50 sm:flex-row sm:items-center"
        >
          <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-cyan-400/10 text-lg font-bold text-cyan-400">
            {step.number}
          </div>

          <div className="flex-1">
            <h3 className="font-bold text-white">
              {step.title}
            </h3>
            <p className="mt-1 text-sm leading-6 text-gray-400">
              {step.description}
            </p>
          </div>

          <span className="w-fit rounded-lg border border-white/10 bg-white/[0.05] px-3 py-2 text-xs text-cyan-300">
            {step.technology}
          </span>
        </motion.div>

        {index !== 4 && (
          <div className="flex justify-center py-2">
            <span className="text-2xl text-cyan-500">↓</span>
          </div>
        )}
      </div>
    ))}
  </div>
</motion.section>

        {/* Model Performance Section */}
        <motion.section
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
          className="mt-20"
        >
          <div className="mb-10 text-center">
            <p className="text-sm font-semibold uppercase tracking-[0.3em] text-cyan-400">
              Evaluation Results
            </p>

            <h2 className="mt-3 text-3xl font-bold sm:text-4xl">
              Model Performance
            </h2>

            <p className="mx-auto mt-4 max-w-2xl text-gray-400">
              Performance metrics achieved by the BERT embedding
              and SVM classification pipeline.
            </p>
          </div>

          <div className="mx-auto grid max-w-3xl gap-6 sm:grid-cols-2">

            <div className="rounded-2xl border border-cyan-400/20 bg-white/[0.03] p-8 text-center transition hover:border-cyan-400/50">
              <p className="text-sm uppercase tracking-widest text-gray-400">
                Accuracy
              </p>

              <p className="mt-4 text-5xl font-bold text-cyan-400">
                ~75%
              </p>

              <p className="mt-3 text-sm text-gray-500">
                Overall classification accuracy
              </p>
            </div>

            <div className="rounded-2xl border border-purple-400/20 bg-white/[0.03] p-8 text-center transition hover:border-purple-400/50">
              <p className="text-sm uppercase tracking-widest text-gray-400">
                F1 Score
              </p>

              <p className="mt-4 text-5xl font-bold text-purple-400">
                ~0.72
              </p>

              <p className="mt-3 text-sm text-gray-500">
                Balance between precision and recall
              </p>
            </div>

          </div>
        </motion.section>
        
{/* ML Architecture Pipeline */}
<motion.section
  initial={{ opacity: 0, y: 30 }}
  whileInView={{ opacity: 1, y: 0 }}
  viewport={{ once: true }}
  transition={{ duration: 0.7 }}
  className="mt-20"
>
  <div className="mb-10 text-center">
    <p className="text-sm font-semibold uppercase tracking-[0.3em] text-cyan-400">
      Under The Hood
    </p>

    <h2 className="mt-3 text-3xl font-bold sm:text-4xl">
      ML Architecture
    </h2>

    <p className="mx-auto mt-4 max-w-2xl text-gray-400">
      From raw text to intelligent sentiment prediction,
      here's how the complete pipeline works.
    </p>
  </div>

  <div className="mx-auto max-w-3xl space-y-3">

    {[
      {
        number: "01",
        title: "User Text Input",
        description: "A review or sentence is submitted for analysis.",
        technology: "Raw Text",
      },
      {
        number: "02",
        title: "Sentence Transformer",
        description: "The all-MiniLM-L6-v2 model converts text into contextual embeddings.",
        technology: "BERT-based Encoder",
      },
      {
        number: "03",
        title: "Numerical Embeddings",
        description: "The generated embedding represents the semantic information of the input.",
        technology: "Vector Representation",
      },
      {
        number: "04",
        title: "SVM Classification",
        description: "The trained Support Vector Machine classifies the embedding.",
        technology: "Scikit-learn",
      },
      {
        number: "05",
        title: "Sentiment Prediction",
        description: "The predicted sentiment is returned to the frontend through FastAPI.",
        technology: "Positive / Negative",
      },
    ].map((step, index) => (
      <div key={step.number}>
        <motion.div
          whileHover={{ scale: 1.02, x: 5 }}
          className="flex flex-col gap-4 rounded-2xl border border-cyan-400/20 bg-white/[0.03] p-5 transition hover:border-cyan-400/50 sm:flex-row sm:items-center"
        >
          <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-cyan-400/10 text-lg font-bold text-cyan-400">
            {step.number}
          </div>

          <div className="flex-1">
            <h3 className="font-bold text-white">
              {step.title}
            </h3>
            <p className="mt-1 text-sm leading-6 text-gray-400">
              {step.description}
            </p>
          </div>

          <span className="w-fit rounded-lg border border-white/10 bg-white/[0.05] px-3 py-2 text-xs text-cyan-300">
            {step.technology}
          </span>
        </motion.div>

        {index !== 4 && (
          <div className="flex justify-center py-2">
            <span className="text-2xl text-cyan-500">↓</span>
          </div>
        )}
      </div>
    ))}
  </div>
</motion.section>


        {/* How It Works + Technology Stack */}
        <section className="mt-14 grid gap-6 md:grid-cols-2">

          <div className="rounded-2xl border border-white/10 bg-white/[0.03] p-7">
            <h3 className="mb-4 text-lg font-bold text-cyan-400">
              How It Works
            </h3>

            <ol className="space-y-3 text-sm leading-6 text-gray-400">
              <li>01. Input text is received by the API.</li>
              <li>02. Sentence Transformer generates embeddings.</li>
              <li>03. SVM classifier predicts the sentiment.</li>
              <li>04. The result is returned to the interface.</li>
            </ol>
          </div>

          <div className="rounded-2xl border border-white/10 bg-white/[0.03] p-7">
            <h3 className="mb-4 text-lg font-bold text-cyan-400">
              Technology Stack
            </h3>

            <div className="flex flex-wrap gap-2">
              {[
                "Python",
                "FastAPI",
                "BERT",
                "Sentence Transformers",
                "SVM",
                "Scikit-learn",
                "NumPy",
                "Next.js",
                "React",
                "Tailwind CSS",
              ].map((tech) => (
                <span
                  key={tech}
                  className="rounded-lg border border-white/10 bg-white/[0.05] px-3 py-2 text-xs text-gray-300"
                >
                  {tech}
                </span>
              ))}
            </div>
          </div>

        </section>

        {/* Footer */}
        <footer className="mt-20 border-t border-white/10 py-8 text-center text-sm text-gray-600">
          Built by Vishal Mahli · AI/ML Portfolio
        </footer>

      </div>
    </main>
  );
}
