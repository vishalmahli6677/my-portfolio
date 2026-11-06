
"use client";

import { motion } from "framer-motion";

const achievements = [
  {
    number: "01",
    title: "Machine Learning",
    organization: "Coursera · Andrew Ng",
    description:
      "Completed machine learning coursework covering supervised learning, unsupervised learning, regression, classification, neural networks and model evaluation.",
    type: "Certification",
    icon: "🤖",
  },
  {
    number: "02",
    title: "Generative AI",
    organization: "Udemy",
    description:
      "Completed a Generative AI course exploring modern AI concepts and the foundations of large language models.",
    type: "Certification",
    icon: "🧠",
  },
  {
    number: "03",
    title: "B.Tech in Information Technology",
    organization: "BIT Sindri · 2025",
    description:
      "Successfully graduated with a Bachelor of Technology degree in Information Technology.",
    type: "Education",
    icon: "🎓",
  },
];

export default function Achievements() {
  return (
    <section id="achievements" className="px-6 py-28">
      <div className="mx-auto max-w-6xl">

        <motion.div
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.7 }}
          className="mb-16 text-center"
        >
          <p className="mb-3 text-sm tracking-[0.3em] text-cyan-400 uppercase">
            Learning & Growth
          </p>

          <h2 className="text-4xl font-bold sm:text-5xl">
            Achievements &{" "}
            <span className="text-cyan-400">Certifications</span>
          </h2>

          <p className="mx-auto mt-5 max-w-2xl leading-7 text-gray-400">
            My educational background and continuous efforts
            towards learning and developing new technical skills.
          </p>
        </motion.div>

        <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          {achievements.map((item, index) => (
            <motion.div
              key={item.number}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.6, delay: index * 0.15 }}
              whileHover={{ y: -7 }}
              className="rounded-2xl border border-white/10 bg-white/[0.03] p-7 backdrop-blur-md transition-colors hover:border-cyan-400/50"
            >
              <div className="mb-6 flex items-center justify-between">
                <span className="text-4xl">
                  {item.icon}
                </span>

                <span className="text-3xl font-bold text-white/10">
                  {item.number}
                </span>
              </div>

              <span className="rounded-full border border-cyan-400/20 bg-cyan-400/10 px-3 py-1 text-xs text-cyan-300">
                {item.type}
              </span>

              <h3 className="mt-5 text-xl font-bold text-white">
                {item.title}
              </h3>

              <p className="mt-2 text-sm font-medium text-cyan-400">
                {item.organization}
              </p>

              <p className="mt-4 text-sm leading-7 text-gray-400">
                {item.description}
              </p>
            </motion.div>
          ))}
        </div>

      </div>
    </section>
  );
}
