# AI Automation Tool

![App Screenshot](assets/resume_automationTool.png)

An AI-powered automation tool that generates structured outputs from user input using reusable prompt workflows. Built with Flask, this application demonstrates prompt engineering, API-ready design, and flexible content generation.

## Features

- Structured prompt workflows for multiple use cases
- Supports email, resume, and product description generation
- Dynamic user input processing
- Clean and responsive web interface
- API-ready architecture with demo mode fallback
- Modular prompt design for extensibility

## Architecture Highlights

- Flask backend handling request routing and processing
- Template-based prompt system for reusable workflows
- JSON-based communication between frontend and backend
- Conditional AI integration with fallback demo mode
- Designed for easy extension into automation pipelines

## Tech Stack

- Python
- Flask
- JavaScript
- HTML5
- CSS3
- python-dotenv

## Running Locally

1. Clone the repository
2. Navigate to the project folder
3. Create and activate a virtual environment
4. Install dependencies with `pip install -r requirements.txt`
5. Run the app with `python app.py`
6. Open `http://127.0.0.1:5000`

## Optional: Enable Real AI Responses

Create a `.env` file in the root directory and add:

`OPENAI_API_KEY=your_api_key_here`

Restart the app to enable live AI responses.

## Future Improvements

- Expanded workflow templates and automation categories
- Integration with external APIs and services
- Export options such as PDF or DOCX
- User accounts and saved workflows
- Deployment as a scalable SaaS tool

## License

This project is for portfolio and educational purposes.
