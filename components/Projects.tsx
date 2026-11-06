

"use client";

import Link from "next/link";
import { motion } from "framer-motion";

const projects = [
  {
    number: "01",
    title: "Sentiment Analysis",
    subtitle: "Natural Language Processing",
    description:
      "Developed a sentiment classification system using BERT embeddings and machine learning classifiers to identify sentiment in text. Experimented with SVM and Logistic Regression.",
    technologies: [
      "Python",
      "BERT",
      "NLP",
      "Scikit-learn",
      "SVM",
      "Logistic Regression",
    ],
    result: "Approximately 75% accuracy",
    category: "Machine Learning",
    status: "Completed",
    link: "/projects/sentiment-analysis",
  },
  {
    number: "02",
    title: "Housing Price Prediction",
    subtitle: "Supervised Machine Learning",
    description:
      "Built a machine learning regression system using Indian property listing data. Performed data cleaning, feature engineering, model comparison and evaluation to estimate property listing prices.",
    technologies: [
      "Python",
      "Pandas",
      "NumPy",
      "Matplotlib",
      "Scikit-learn",
      "Extra Trees Regressor",
      "FastAPI",
    ],
    result: "MAE: Approximately ₹27.52 lakh",
    category: "Data Science",
    status: "Completed",
    link: "/projects/housing-price-prediction",
  },
  {
    number: "03",
    title: "Email Spam Classification",
    subtitle: "Text Classification",
    description:
      "Explored text preprocessing and supervised machine learning techniques to classify email messages as spam or legitimate messages.",
    technologies: [
      "Python",
      "NLP",
      "Pandas",
      "Scikit-learn",
      "Text Processing",
    ],
    result: "Binary classification project",
    category: "Machine Learning",
    status: "Completed",
  },
  {
    number: "04",
    title: "Intelligent Document Q&A Assistant",
    subtitle: "Retrieval-Augmented Generation",
    description:
      "Building an intelligent document question-answering system that allows users to upload PDF files, retrieve relevant information through semantic search and generate context-aware answers using RAG architecture.",
    technologies: [
      "Python",
      "FastAPI",
      "LangChain",
      "Sentence Transformers",
      "FAISS",
      "LLMs",
    ],
    result: "PDF-based question answering",
    category: "Generative AI",
    status: "In Progress",
  },
];

export default function Projects() {
  return (
    <section id="projects" className="px-6 py-28">
      <div className="mx-auto max-w-6xl">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.7 }}
          className="mb-16 text-center"
        >
          <p className="mb-3 text-sm tracking-[0.3em] text-cyan-400 uppercase">
            What I've built
          </p>

          <h2 className="text-4xl font-bold sm:text-5xl">
            My <span className="text-cyan-400">Projects</span>
          </h2>

          <p className="mx-auto mt-5 max-w-2xl leading-7 text-gray-400">
            A collection of projects where I've applied programming,
            machine learning and data analysis to solve practical problems.
          </p>
        </motion.div>

        <div className="grid gap-7 md:grid-cols-2 lg:grid-cols-3">
          {projects.map((project, index) => {
            const card = (
              <motion.article
                key={project.number}
                initial={{ opacity: 0, y: 35 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.6, delay: index * 0.15 }}
                whileHover={{ y: -8 }}
                className="group relative flex h-full flex-col overflow-hidden rounded-2xl border border-white/10 bg-white/[0.03] p-7 backdrop-blur-md transition-colors hover:border-cyan-400/50"
              >
                <div className="mb-7 flex items-center justify-between">
                  <span className="text-4xl font-bold text-white/10">
                    {project.number}
                  </span>

                  <span className="rounded-full border border-cyan-400/20 bg-cyan-400/10 px-3 py-1 text-xs text-cyan-300">
                    {project.category}
                  </span>
                </div>

                <div className="mb-3">
                  <span
                    className={`rounded-full px-3 py-1 text-xs ${
                      project.status === "In Progress"
                        ? "border border-amber-400/30 bg-amber-400/10 text-amber-300"
                        : "border border-emerald-400/20 bg-emerald-400/10 text-emerald-300"
                    }`}
                  >
                    {project.status}
                  </span>
                </div>

                <p className="mb-2 text-xs tracking-wider text-cyan-400 uppercase">
                  {project.subtitle}
                </p>

                <h3 className="mb-4 text-2xl font-bold text-white transition-colors group-hover:text-cyan-300">
                  {project.title}
                </h3>

                <p className="mb-7 flex-grow text-sm leading-7 text-gray-400">
                  {project.description}
                </p>

                <div className="mb-6">
                  <p className="mb-3 text-xs font-semibold tracking-wider text-gray-500 uppercase">
                    Technologies
                  </p>

                  <div className="flex flex-wrap gap-2">
                    {project.technologies.map((technology) => (
                      <span
                        key={technology}
                        className="rounded-md border border-white/10 bg-white/[0.05] px-2.5 py-1.5 text-xs text-gray-300"
                      >
                        {technology}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="border-t border-white/10 pt-5">
                  <p className="text-xs text-gray-500">
                    PROJECT HIGHLIGHT
                  </p>

                  <p className="mt-2 font-medium text-cyan-300">
                    {project.result}
                  </p>
                </div>

                {project.link && (
                  <div className="mt-6 flex items-center justify-between border-t border-white/10 pt-5 text-sm font-semibold text-cyan-400">
                    <span>Explore Live Project</span>

                    <span className="transition-transform group-hover:translate-x-2">
                      →
                    </span>
                  </div>
                )}
              </motion.article>
            );

            return project.link ? (
              <Link
                key={project.number}
                href={project.link}
                className="block h-full cursor-pointer"
                aria-label={`Open ${project.title} live project`}
              >
                {card}
              </Link>
            ) : (
              <div key={project.number} className="h-full">
                {card}
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}



