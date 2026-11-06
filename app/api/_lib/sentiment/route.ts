
import { NextResponse } from "next/server";

export async function POST(request: Request) {
  try {
    const body = await request.json();

    const response = await fetch(
      "http://127.0.0.1:8000/predict",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          review: body.review,
        }),
      }
    );

    const result = await response.json();

    if (!response.ok) {
      return NextResponse.json(
        { error: "Sentiment prediction failed" },
        { status: response.status }
      );
    }

    return NextResponse.json(result);

  } catch (error) {
    console.error("Sentiment API error:", error);

    return NextResponse.json(
      { error: "Unable to connect to the ML backend" },
      { status: 503 }
    );
  }
}
