
"use client";

import { motion } from "framer-motion";

const skills = [
  {
    category: "Programming",
    items: ["Python", "SQL", "C++"],
  },
  {
    category: "Machine Learning",
    items: ["Scikit-learn", "Supervised Learning", "Unsupervised Learning", "Model Evaluation"],
  },
  {
    category: "Data Analytics",
    items: ["Pandas", "NumPy", "Matplotlib", "Excel", "Power BI"],
  },
  {
    category: "Generative AI",
    items: ["LLMs", "RAG", "Sentence Transformers", "FAISS"],
  },
  {
    category: "Tools & Technologies",
    items: ["Git", "GitHub", "Jupyter Notebook", "VS Code"],
  },
];

export default function About() {
  return (
    <section id="about" className="px-6 py-28">
      <div className="mx-auto max-w-6xl">

        <motion.div
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.7 }}
          className="mb-16 text-center"
        >
          <p className="mb-3 text-sm tracking-[0.3em] text-cyan-400 uppercase">
            Get to know me
          </p>

          <h2 className="text-4xl font-bold sm:text-5xl">
            About <span className="text-cyan-400">Me</span>
          </h2>
        </motion.div>

        <div className="grid gap-12 md:grid-cols-2">

          <motion.div
            initial={{ opacity: 0, x: -30 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.7 }}
            className="rounded-2xl border border-white/10 bg-white/[0.03] p-8 backdrop-blur-md"
          >
            <h3 className="mb-6 text-2xl font-semibold text-white">
              My Journey
            </h3>

            <p className="leading-8 text-gray-400">
              I'm a B.Tech graduate in Information Technology from
              BIT Sindri, with a strong interest in Artificial Intelligence,
              Machine Learning and Data Science.
            </p>

            <p className="mt-5 leading-8 text-gray-400">
              My technical journey includes working with Python,
              SQL, data analysis and machine learning algorithms.
              I enjoy exploring datasets, developing predictive models
              and understanding how intelligent systems solve
              real-world problems.
            </p>

            <p className="mt-5 leading-8 text-gray-400">
              Currently, I'm expanding my knowledge of Generative AI
              and exploring technologies such as Large Language Models
              and Retrieval-Augmented Generation.
            </p>

            <div className="mt-8 border-t border-white/10 pt-6">
              <p className="text-sm text-gray-500">EDUCATION</p>
              <h4 className="mt-2 text-lg font-semibold text-cyan-300">
                B.Tech – Information Technology
              </h4>
              <p className="mt-1 text-gray-400">
                BIT Sindri · Graduated 2025
              </p>
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, x: 30 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.7 }}
          >
            <h3 className="mb-6 text-2xl font-semibold text-white">
              Technical Skills
            </h3>

            <div className="grid gap-4 sm:grid-cols-2">
              {skills.map((skill, index) => (
                <motion.div
                  key={skill.category}
                  whileHover={{ y: -5, borderColor: "rgba(34,211,238,0.5)" }}
                  transition={{ duration: 0.2 }}
                  className="rounded-xl border border-white/10 bg-white/[0.03] p-5 backdrop-blur-md"
                >
                  <h4 className="mb-4 font-semibold text-cyan-300">
                    {skill.category}
                  </h4>

                  <div className="flex flex-wrap gap-2">
                    {skill.items.map((item) => (
                      <span
                        key={item}
                        className="rounded-lg border border-white/10 bg-white/[0.05] px-3 py-2 text-xs text-gray-300"
                      >
                        {item}
                      </span>
                    ))}
                  </div>
                </motion.div>
              ))}
            </div>
          </motion.div>

        </div>
      </div>
    </section>
  );
}
