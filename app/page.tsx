

import NeuralCanvas from "../components/NeuralCanvas";
import CrawlingCreatures from "../components/CrawlingCreatures";
import Navbar from "../components/Navbar";
import Hero from "../components/Hero";
import About from "../components/About";
import Projects from "../components/Projects";
import Achievements from "../components/Achievements";
import Contact from "../components/Contact";

export default function Home() {
  return (
    <main className="relative min-h-screen overflow-hidden bg-[#050816] text-white">
      <NeuralCanvas />

      <CrawlingCreatures />

      <Navbar />

      <div className="relative z-10">
        <Hero />
        <About />
        <Projects />
        <Achievements />
        <Contact />
      </div>
    </main>
  );
}





