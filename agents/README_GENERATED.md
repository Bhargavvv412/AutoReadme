# AI Hydration Tracker

## Overview

The AI Hydration Tracker is a comprehensive application designed to help users monitor their water intake, receive personalized hydration feedback, and visualize their consumption history. It combines a robust backend API for data management and AI analysis, a persistent database for storing user data, and an intuitive Streamlit-based frontend for user interaction.

This project acts as the orchestrator that brings together all its components: the database for data storage, an AI agent for intelligent analysis, a web API for external access, and visualization libraries for user-friendly data presentation. It provides the core user experience by allowing users to interact with the application, log their hydration, view their progress, and receive actionable insights from the AI, thus making the entire system functional and valuable to the end-user.

## Features

*   **AI-Powered Hydration Analysis:** Utilizes a Google Gemini Large Language Model (LLM) to analyze user water intake and provide personalized hydration status and suggestions.
*   **Web API Interface:** A FastAPI application providing endpoints to log water intake and retrieve complete user history.
*   **Interactive Dashboard:** A Streamlit-based user interface for:
    *   Logging daily water intake.
    *   Viewing historical water intake in tabular format.
    *   Visualizing water intake trends with interactive line graphs.
    *   Receiving real-time AI feedback on individual intake logs and daily summaries.
*   **Persistent Data Storage:** Integrates with a MongoDB database to securely store user profiles and water intake logs.
*   **Secure API Key Management:** Uses `dotenv` to load sensitive API keys and database URIs from environment variables, ensuring secure configuration.
*   **Robust Data Validation:** Leverages Pydantic for request body validation in the API.

## Installation

To set up and run the AI Hydration Tracker, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/ai-hydration-tracker.git
    cd ai-hydration-tracker
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the root directory of the project with the following variables:
    ```env
    GEMINI_API_KEY="YOUR_GOOGLE_GEMINI_API_KEY"
    MONGO_URI="YOUR_MONGODB_CONNECTION_STRING"
    ```
    *   Replace `"YOUR_GOOGLE_GEMINI_API_KEY"` with your actual Google Gemini API key.
    *   Replace `"YOUR_MONGODB_CONNECTION_STRING"` with your MongoDB connection string (e.g., `mongodb://localhost:27017/hydration_db` or a MongoDB Atlas URI).

## Usage

The application can be run in two main ways: as a web API or as an interactive Streamlit dashboard.

### 1. Running the FastAPI Application (Backend API)

To start the API server:

```bash
uvicorn api:app --reload
```
The API will be accessible at `http://127.0.0.1:8000`. You can access the interactive API documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

**Available Endpoints:**

*   **`POST /log-intake`**: Log a user's water intake and get AI feedback.
    *   Request Body Example: `{"user_id": "test_user", "intake_ml": 500}`
*   **`GET /history/{user_id}`**: Retrieve the complete water intake history for a specific user.

### 2. Running the Streamlit Dashboard (Frontend UI)

To launch the interactive dashboard:

```bash
streamlit run dashboard.py
```
This will open the application in your web browser, typically at `http://localhost:8501`.

Here, you can:
*   Enter your name and water intake in milliliters.
*   View your historical intake logs.
*   See an interactive graph of your intake over time.
*   Receive AI-powered feedback on your hydration levels.

## File Descriptions

*   **`agent.py`**:
    This file serves as the core AI component for analyzing water intake and providing hydration feedback. It initializes a Google Gemini Large Language Model (LLM) for hydration-related tasks, defines a `WaterIntakeAgent` class to interact with this LLM, analyzes user water consumption, and generates personalized feedback. It securely manages API keys using `dotenv`. This file is central to the project's intelligence, providing the AI-powered analysis and feedback mechanism.

*   **`api.py`**:
    This file initializes a FastAPI application, serving as the primary web interface. It defines a `POST /log-intake` endpoint to record water intake and trigger AI analysis, and a `GET /history/{user_id}` endpoint to retrieve intake history. It uses Pydantic for data validation and integrates with the `WaterIntakeAgent` and the `db` module for data persistence. This file is the core public interface and entry point for the application, making the backend services accessible as a consumable web API.

*   **`dashboard.py`**:
    This file serves as the primary user interface and control center for the application. It presents a Streamlit-based UI, allowing users to log water intake, visualize their intake history using Pandas and Matplotlib, and receive immediate AI-powered feedback from a `WaterIntakeAgent`. It employs Streamlit's session state to manage the AI agent instance and application flow. This file is the frontend face of the AI Water Tracker, providing the core user experience and orchestrating the interaction between other project components.

*   **`db.py`**:
    This file acts as the core data access layer. It establishes a connection to a MongoDB database using `mongoengine`, defining data models for `User` and `WaterLog`. It provides functions for `log_intake` (to create users and record intake) and `get_intake_history` (to retrieve user-specific logs). It also includes example usage. This file provides the fundamental capabilities to persistently store, retrieve, and manage user data and their water intake logs, abstracting low-level database interactions.

## Author Info

*   **Your Name** - [Your GitHub Profile](https://github.com/your-username) / [Your Website/LinkedIn]