# Jelly AI Agent Backend

## Overview
The Jelly AI Agent is a powerful AI-driven tool designed to assist users with programming tasks, provide real-time chat interactions, and facilitate code execution. This backend component is built using Python and integrates with the LangGraph framework for enhanced capabilities.

## Project Structure
The backend is organized into several key directories and files:

- **src/**: Contains the main source code for the backend.
  - **agent/**: Implements the core functionalities of the Jelly AI agent.
    - `langgraph_agent.py`: Main agent implementation.
    - `tools.py`: Utility functions for the agent.
    - `rag_system.py`: Implements the Retrieval-Augmented Generation (RAG) system.
  - **api/**: Defines the API routes and server setup.
    - **routes/**: Contains individual route definitions.
      - `chat.py`: API routes for chat functionalities.
      - `code.py`: API routes for code execution.
      - `knowledge.py`: API routes for knowledge retrieval.
    - `server.py`: Sets up the API server and integrates routes.
  - **services/**: Contains services for executing code and managing learning.
    - `code_executor.py`: Logic for executing code snippets.
    - `rag_service.py`: Implements the RAG service.
    - `learning_service.py`: Manages learning capabilities.
  - **models/**: Defines data schemas used in the application.
    - `schemas.py`: Data schemas for API requests and responses.
  - **utils/**: Utility functions and configuration settings.
    - `config.py`: Configuration settings for the backend.
    - `helpers.py`: Utility functions for various tasks.

## Installation
To set up the backend, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd jelly-ai-agent/backend
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the API server:
   ```
   python src/api/server.py
   ```

## Usage
Once the server is running, you can interact with the Jelly AI agent through the defined API endpoints. The agent can handle chat interactions, execute code snippets, and retrieve knowledge based on user queries.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.