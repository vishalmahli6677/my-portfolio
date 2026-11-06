
"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { motion } from "framer-motion";

const API_URL = "http://127.0.0.1:8001";

type FormOptions = {
  location: string[];
  Transaction: string[];
  Furnishing: string[];
  facing: string[];
  Ownership: string[];
};

type PredictionResult = {
  success: boolean;
  predicted_price: number;
  price_in_lakhs: number;
  model: string;
  currency: string;
  message: string;
};

const initialForm = {
  location: "mumbai",
  carpet_area_sqft: "1000",
  bhk: "2",
  bathroom: "2",
  balcony: "1",
  transaction: "Resale",
  furnishing: "Semi-Furnished",
  facing: "East",
  ownership: "Freehold",
  floor_number: "5",
  total_floors: "15",
  covered_parking: "1",
  open_parking: "0",
};

export default function HousingPricePredictionPage() {
  const [options, setOptions] = useState<FormOptions | null>(null);
  const [form, setForm] = useState(initialForm);
  const [loading, setLoading] = useState(false);
  const [fetchingOptions, setFetchingOptions] = useState(true);
  const [result, setResult] = useState<PredictionResult | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchOptions = async () => {
      try {
        const response = await fetch(`${API_URL}/options`);

        if (!response.ok) {
          throw new Error("Unable to load property options.");
        }

        const data = await response.json();
        setOptions(data);
      } catch {
        setError(
          "Cannot connect to the backend. Please make sure the FastAPI server is running."
        );
      } finally {
        setFetchingOptions(false);
      }
    };

    fetchOptions();
  }, []);

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });

    setResult(null);
    setError("");
  };

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const payload = {
        location: form.location,
        carpet_area_sqft: Number(form.carpet_area_sqft),
        bhk: Number(form.bhk),
        bathroom: Number(form.bathroom),
        balcony: Number(form.balcony),
        transaction: form.transaction,
        furnishing: form.furnishing,
        facing: form.facing,
        ownership: form.ownership,
        floor_number: Number(form.floor_number),
        total_floors: Number(form.total_floors),
        covered_parking: Number(form.covered_parking),
        open_parking: Number(form.open_parking),
      };

      const response = await fetch(`${API_URL}/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Prediction failed.");
      }

      setResult(data);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const inputClass =
    "w-full rounded-xl border border-white/10 bg-[#0b1224] px-4 py-3 text-white outline-none transition focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400";

  const labelClass = "mb-2 block text-sm font-medium text-gray-300";

  const sectionClass =
    "rounded-2xl border border-white/10 bg-white/[0.03] p-6 md:p-8";

  const formatPrice = (price: number) =>
    new Intl.NumberFormat("en-IN", {
      style: "currency",
      currency: "INR",
      maximumFractionDigits: 0,
    }).format(price);

  const renderSelect = (
    label: string,
    name: keyof FormOptions,
    value: string
  ) => (
    <div>
      <label className={labelClass}>{label}</label>
      <select
        name={name}
        value={value}
        onChange={handleChange}
        className={inputClass}
        required
      >
        {options?.[name]?.map((item) => (
          <option key={item} value={item}>
            {item.replaceAll("-", " ")}
          </option>
        ))}
      </select>
    </div>
  );

  const renderNumberInput = (
    label: string,
    name: keyof typeof initialForm,
    min = 0
  ) => (
    <div>
      <label className={labelClass}>{label}</label>
      <input
        type="number"
        name={name}
        value={form[name]}
        onChange={handleChange}
        min={min}
        step="any"
        required
        className={inputClass}
      />
    </div>
  );

  return (
    <main className="relative min-h-screen overflow-hidden bg-[#050816] px-5 py-12 text-white md:px-10">
      {/* Background effects */}
      <div className="pointer-events-none absolute left-[-150px] top-20 h-96 w-96 rounded-full bg-cyan-500/10 blur-[120px]" />
      <div className="pointer-events-none absolute right-[-150px] top-[500px] h-96 w-96 rounded-full bg-blue-600/10 blur-[120px]" />

      <div className="relative z-10 mx-auto max-w-6xl">
        {/* Back navigation */}
        <Link
          href="/"
          className="inline-flex items-center gap-2 text-sm text-gray-400 transition hover:text-cyan-400"
        >
          ← Back to Portfolio
        </Link>

        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 25 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7 }}
          className="mb-12 mt-10 text-center"
        >
          <div className="mb-5 inline-flex rounded-full border border-cyan-400/20 bg-cyan-400/10 px-4 py-2 text-xs font-semibold uppercase tracking-[0.25em] text-cyan-300">
            Machine Learning Project
          </div>

          <h1 className="text-4xl font-bold tracking-tight md:text-6xl">
            Housing Price{" "}
            <span className="bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
              Prediction
            </span>
          </h1>

          <p className="mx-auto mt-5 max-w-2xl text-sm leading-7 text-gray-400 md:text-base">
            Estimate Indian property listing prices using machine learning.
            Enter your property details and get an instant prediction.
          </p>

          <div className="mt-7 flex flex-wrap justify-center gap-3 text-xs text-gray-400">
            <span className="rounded-full border border-white/10 bg-white/5 px-4 py-2">
              Extra Trees Regressor
            </span>
            <span className="rounded-full border border-white/10 bg-white/5 px-4 py-2">
              81 Supported Locations
            </span>
            <span className="rounded-full border border-white/10 bg-white/5 px-4 py-2">
              Python + Scikit-learn
            </span>
          </div>
        </motion.div>

        {/* Main content */}
        <div className="grid items-start gap-8 lg:grid-cols-[1.4fr_0.8fr]">
          {/* Form */}
          <motion.section
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.1 }}
            className={sectionClass}
          >
            <div className="mb-7">
              <h2 className="text-2xl font-bold">Property Details</h2>
              <p className="mt-2 text-sm text-gray-400">
                Enter the details of the property you want to evaluate.
              </p>
            </div>

            {fetchingOptions ? (
              <p className="py-10 text-center text-cyan-300">
                Loading property options...
              </p>
            ) : options ? (
              <form onSubmit={handleSubmit} className="space-y-8">
                {/* Location */}
                <div>
                  <h3 className="mb-5 text-lg font-semibold text-cyan-300">
                    Location
                  </h3>
                  {renderSelect("City", "location", form.location)}
                </div>

                {/* Property details */}
                <div>
                  <h3 className="mb-5 text-lg font-semibold text-cyan-300">
                    Property Information
                  </h3>

                  <div className="grid gap-5 sm:grid-cols-2">
                    {renderNumberInput(
                      "Carpet Area (sq. ft.)",
                      "carpet_area_sqft",
                      1
                    )}
                    {renderNumberInput("BHK", "bhk", 1)}
                    {renderNumberInput("Bathrooms", "bathroom")}
                    {renderNumberInput("Balconies", "balcony")}
                  </div>
                </div>

                {/* Property features */}
                <div>
                  <h3 className="mb-5 text-lg font-semibold text-cyan-300">
                    Property Features
                  </h3>

                  <div className="grid gap-5 sm:grid-cols-2">
                    {renderSelect(
                      "Transaction Type",
                      "Transaction",
                      form.transaction
                    )}
                    {renderSelect(
                      "Furnishing",
                      "Furnishing",
                      form.furnishing
                    )}
                    {renderSelect("Facing", "facing", form.facing)}
                    {renderSelect(
                      "Ownership",
                      "Ownership",
                      form.ownership
                    )}
                  </div>
                </div>

                {/* Floor and parking */}
                <div>
                  <h3 className="mb-5 text-lg font-semibold text-cyan-300">
                    Floor & Parking Details
                  </h3>

                  <div className="grid gap-5 sm:grid-cols-2">
                    {renderNumberInput("Floor Number", "floor_number")}
                    {renderNumberInput("Total Floors", "total_floors")}
                    {renderNumberInput(
                      "Covered Parking",
                      "covered_parking"
                    )}
                    {renderNumberInput(
                      "Open Parking",
                      "open_parking"
                    )}
                  </div>
                </div>

                {error && (
                  <div className="rounded-xl border border-red-500/20 bg-red-500/10 p-4 text-sm text-red-300">
                    {error}
                  </div>
                )}

                <button
                  type="submit"
                  disabled={loading}
                  className="w-full rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 py-4 font-semibold text-white shadow-lg shadow-cyan-500/20 transition hover:scale-[1.01] hover:shadow-cyan-500/30 disabled:cursor-not-allowed disabled:opacity-60"
                >
                  {loading ? "Analyzing Property..." : "Predict Property Price →"}
                </button>
              </form>
            ) : (
              <div className="rounded-xl border border-red-500/20 bg-red-500/10 p-4 text-sm text-red-300">
                {error || "Unable to load form options."}
              </div>
            )}
          </motion.section>

          {/* Prediction result */}
          <motion.aside
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.2 }}
            className="space-y-6"
          >
            <div className={sectionClass}>
              <div className="mb-7 flex items-center justify-between">
                <h2 className="text-xl font-bold">Prediction Result</h2>
                <span className="rounded-full border border-cyan-400/20 bg-cyan-400/10 px-3 py-1 text-xs text-cyan-300">
                  Live
                </span>
              </div>

              {result ? (
                <motion.div
                  key={result.predicted_price}
                  initial={{ opacity: 0, scale: 0.95 }}
                  animate={{ opacity: 1, scale: 1 }}
                  className="py-5"
                >
                  <p className="text-sm text-gray-400">
                    Estimated Listing Price
                  </p>

                  <h3 className="mt-3 break-words text-3xl font-bold text-cyan-300 md:text-4xl">
                    {formatPrice(result.predicted_price)}
                  </h3>

                  <p className="mt-3 text-sm text-gray-400">
                    ₹{result.price_in_lakhs.toFixed(2)} Lakhs
                  </p>

                  <div className="mt-7 rounded-xl border border-cyan-400/20 bg-cyan-400/5 p-5">
                    <p className="text-xs uppercase tracking-wider text-gray-400">
                      Model Used
                    </p>
                    <p className="mt-2 font-semibold text-white">
                      {result.model}
                    </p>
                    <p className="mt-2 text-xs text-green-400">
                      ✓ Prediction generated successfully
                    </p>
                  </div>
                </motion.div>
              ) : (
                <div className="flex min-h-[280px] flex-col items-center justify-center text-center">
                  <div className="mb-5 flex h-20 w-20 items-center justify-center rounded-2xl border border-cyan-400/20 bg-cyan-400/10 text-3xl">
                    ₹
                  </div>

                  <h3 className="text-lg font-semibold text-gray-200">
                    Your Prediction Awaits
                  </h3>

                  <p className="mt-3 max-w-xs text-sm leading-6 text-gray-500">
                    Fill in the property details and click the predict button
                    to generate an estimated price.
                  </p>
                </div>
              )}
            </div>

            {/* Model information */}
            <div className={sectionClass}>
              <h3 className="mb-5 font-semibold">Model Performance</h3>

              <div className="space-y-5">
                <div>
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-400">R² Score</span>
                    <span className="font-semibold text-cyan-300">
                      0.6662
                    </span>
                  </div>
                  <div className="mt-2 h-2 overflow-hidden rounded-full bg-white/10">
                    <div className="h-full w-[66.62%] rounded-full bg-cyan-400" />
                  </div>
                </div>

                <div>
                  <p className="text-xs text-gray-400">Mean Absolute Error</p>
                  <p className="mt-1 font-semibold text-white">
                    ₹27.52 Lakhs
                  </p>
                </div>

                <div>
                  <p className="text-xs text-gray-400">Algorithm</p>
                  <p className="mt-1 font-semibold text-white">
                    Extra Trees Regressor
                  </p>
                </div>
              </div>
            </div>

            {/* Disclaimer */}
            <div className="rounded-2xl border border-yellow-500/20 bg-yellow-500/5 p-5">
              <h3 className="mb-2 text-sm font-semibold text-yellow-300">
                Important Disclaimer
              </h3>
              <p className="text-xs leading-6 text-gray-400">
                Predictions are estimates based on historical property
                listing data. They are not verified market valuations or
                guaranteed transaction prices. Actual prices may vary.
              </p>
            </div>
          </motion.aside>
        </div>

        <footer className="mt-16 border-t border-white/10 py-7 text-center text-xs text-gray-500">
          Built with Python, Scikit-learn, FastAPI and Next.js
        </footer>
      </div>
    </main>
  );
}
