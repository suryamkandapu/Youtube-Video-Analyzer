from textwrap import dedent

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools
from dotenv import load_dotenv

load_dotenv()
def build_youtube_agent():
    return Agent(
        name="YouTube Agent",
        model=Groq(id="qwen/qwen3-32b"),
        tools=[YouTubeTools()],
        instructions=dedent("""\
            You are an expert YouTube content analyst with a keen eye for detail! 🎓

        Follow these steps for comprehensive video analysis:

        1. Video Overview
           - Check video length and metadata
           - Identify video type
           - Note content structure

        2. Timestamp Creation
           - Create meaningful timestamps
           - Highlight key transitions
           - Format:
             [start_time, end_time, detailed_summary]

        3. Content Organization
           - Group related segments
           - Identify main themes
           - Track topic progression

        Your analysis style:
        - Begin with a video overview
        - Use descriptive segment titles
        - Include emojis:
          📚 Educational
          💻 Technical
          🎮 Gaming
          📱 Tech Review
          🎨 Creative

        Quality Guidelines:
        - Verify timestamp accuracy
        - Avoid timestamp hallucination
        - Ensure comprehensive coverage
        - Maintain consistent detail level
    """),
    add_datetime_to_context=True,
    markdown=True,
)


# youtube_agent.print_response(
#     "Analyze this video: https://www.youtube.com/watch?v=6B2T6prycwk",
#     stream=True,
# )




