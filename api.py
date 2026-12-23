
import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from agent.graph import agent


logging.basicConfig(
    filename="log.log",
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="CodePilotAI API",
    description="AI-powered Software Engineering Agent API",
    version="1.0.0"
)


class ProjectRequest(BaseModel):
    user_prompt: str


@app.get("/")
def home():
    logger.info("API health check requested")

    return {
        "message": "CodePilotAI API is running"
    }


@app.post("/generate")
def generate_project(request: ProjectRequest):

    logger.info("Project generation request received")

    try:
        result = agent.invoke(
            {"user_prompt": request.user_prompt},
            {"recursion_limit": 100}
        )

        logger.info("Project generation completed successfully")

        return {
            "success": True,
            "result": str(result)
        }

    except Exception:
        logger.exception("Project generation failed")

        raise HTTPException(
            status_code=500,
            detail="Project generation failed. Check log.log for details."
        )
