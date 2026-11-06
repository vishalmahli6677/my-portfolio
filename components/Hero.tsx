
"use client";

import { motion } from "framer-motion";
import InteractiveProfile from "./InteractiveProfile";

export default function Hero() {
  return (
    <section
      id="home"
      className="relative flex min-h-screen items-center px-6 py-24 md:px-12 lg:px-20"
    >
      <div className="mx-auto grid w-full max-w-7xl grid-cols-1 items-center gap-14 lg:grid-cols-2">

        {/* LEFT SIDE - INTRODUCTION */}
        <div className="text-center lg:text-left">

          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="mb-6 text-sm font-medium uppercase tracking-[0.3em] text-cyan-400"
          >
            Hello, I'm
          </motion.p>

          <motion.h1
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="text-5xl font-bold tracking-tight sm:text-7xl"
          >
            Vishal{" "}
            <span className="bg-gradient-to-r from-cyan-400 via-blue-400 to-purple-500 bg-clip-text text-transparent">
              Mahali
            </span>
          </motion.h1>

          <motion.h2
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="mt-6 text-xl font-medium text-gray-300 sm:text-2xl"
          >
            Aspiring AI/ML Engineer
          </motion.h2>

          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.4 }}
            className="mx-auto mt-6 max-w-xl text-base leading-8 text-gray-400 sm:text-lg lg:mx-0"
          >
            B.Tech graduate in Information Technology from BIT Sindri,
            passionate about Python, Machine Learning, Data Science,
            and Generative AI. I enjoy transforming data into meaningful
            insights and building intelligent solutions to real-world problems.
          </motion.p>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.6 }}
            className="mt-10 flex flex-col items-center justify-center gap-5 sm:flex-row lg:justify-start"
          >
            <a
              href="#projects"
              className="rounded-xl bg-cyan-500 px-8 py-4 font-semibold text-[#050816] transition hover:scale-105 hover:bg-cyan-400"
            >
              Explore My Projects →
            </a>

            <a
              href="/resume.pdf"
              target="_blank"
              rel="noopener noreferrer"
              className="rounded-xl border border-cyan-400/50 px-8 py-4 font-semibold text-cyan-300 transition hover:scale-105 hover:bg-cyan-400/10"
            >
              View Resume ↗
            </a>
          </motion.div>

          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 1, delay: 1 }}
            className="mt-16 text-xs tracking-widest text-gray-500 sm:text-sm"
          >
            PYTHON • MACHINE LEARNING • DATA SCIENCE • GENERATIVE AI
          </motion.div>
        </div>

        {/* RIGHT SIDE - INTERACTIVE PROFILE */}
        <motion.div
          initial={{ opacity: 0, scale: 0.9, x: 30 }}
          animate={{ opacity: 1, scale: 1, x: 0 }}
          transition={{ duration: 1, delay: 0.3 }}
          className="flex justify-center lg:justify-end"
        >
          <InteractiveProfile />
        </motion.div>

      </div>
    </section>
  );
}
