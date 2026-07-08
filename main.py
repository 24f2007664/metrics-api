from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import time
import uuid


app = FastAPI()


# Your assigned CORS origin
from fastapi.middleware.cors import CORSMiddleware


allowed_origin = "https://dash-04pcb3.example.com"


app.add_middleware(
    CORSMiddleware,
    allow_origins=[allowed_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Middleware for required headers
@app.middleware("http")
async def add_headers(request: Request, call_next):

    start = time.time()

    response = await call_next(request)

    duration = time.time() - start

    response.headers["X-Request-ID"] = str(uuid.uuid4())
    response.headers["X-Process-Time"] = str(round(duration, 6))

    return response



@app.get("/stats")
def calculate_stats(values: str):

    # Convert "1,2,3" into [1,2,3]
    numbers = [
        int(x)
        for x in values.split(",")
    ]

    count = len(numbers)

    total = sum(numbers)

    minimum = min(numbers)

    maximum = max(numbers)

    mean = total / count


    return {
        "email": "24f2007664@ds.study.iitm.ac.in",
        "count": count,
        "sum": total,
        "min": minimum,
        "max": maximum,
        "mean": round(mean, 2)
    }