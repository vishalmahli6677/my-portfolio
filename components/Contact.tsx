
"use client";

import { motion } from "framer-motion";

const contactLinks = [
  {
    title: "Email",
    detail: "Let's discuss opportunities",
    icon: "✉",
    link: "mailto:YOUR_EMAIL@example.com",
  },
  {
    title: "GitHub",
    detail: "Explore my projects",
    icon: "⌘",
    link: "https://github.com/vishalmahli6677",
  },
  {
    title: "LinkedIn",
    detail: "Let's connect professionally",
    icon: "in",
    link: "YOUR_LINKEDIN_URL",
  },
];

export default function Contact() {
  return (
    <section
      id="contact"
      className="relative px-6 py-28"
    >
      <div className="mx-auto max-w-6xl">

        <motion.div
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.7 }}
          className="mb-14 text-center"
        >
          <p className="mb-3 text-sm font-semibold uppercase tracking-[0.3em] text-cyan-400">
            Get In Touch
          </p>

          <h2 className="text-4xl font-bold md:text-5xl">
            Let's Build Something{" "}
            <span className="bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
              Amazing
            </span>
          </h2>

          <p className="mx-auto mt-5 max-w-2xl text-gray-400">
            I'm open to opportunities in AI, Machine Learning,
            Data Science, and Software Development.
            Feel free to reach out!
          </p>
        </motion.div>

        <div className="grid gap-6 md:grid-cols-3">
          {contactLinks.map((item, index) => (
            <motion.a
              key={item.title}
              href={item.link}
              target={item.title === "Email" ? undefined : "_blank"}
              rel="noreferrer"
              initial={{ opacity: 0, y: 25 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: index * 0.15 }}
              className="group rounded-2xl border border-white/10 bg-white/[0.03] p-8 backdrop-blur-xl transition duration-300 hover:-translate-y-2 hover:border-cyan-400/50 hover:bg-cyan-400/[0.05]"
            >
              <div className="mb-6 flex h-14 w-14 items-center justify-center rounded-xl border border-cyan-400/20 bg-cyan-400/10 text-2xl font-bold text-cyan-400 transition group-hover:bg-cyan-400 group-hover:text-[#050816]">
                {item.icon}
              </div>

              <h3 className="text-xl font-semibold text-white">
                {item.title}
              </h3>

              <p className="mt-2 text-sm text-gray-400">
                {item.detail}
              </p>

              <p className="mt-6 text-sm font-medium text-cyan-400">
                Connect with me →
              </p>
            </motion.a>
          ))}
        </div>

        <div className="mt-20 border-t border-white/10 pt-8 text-center">
          <p className="text-sm text-gray-500">
            © 2026 Vishal Mahli. Built with passion and curiosity.
          </p>
          <p className="mt-2 text-xs text-gray-600">
            Designed & Developed by Vishal
          </p>
        </div>

      </div>
    </section>
  );
}
