# Jelly AI Agent

Welcome to the Jelly AI Agent project! This project is designed to provide a powerful AI agent powered by LangGraph and Web3 technologies. The Jelly AI Agent can assist users with programming tasks, provide real-time chat interactions, and execute code snippets across multiple programming languages.

## Project Structure

The project is organized into two main parts: **frontend** and **backend**.

### Frontend

The frontend is built using React and TypeScript. It includes the following key components:

- **Chat Interface**: A chatbox for user interaction, allowing users to communicate with the Jelly AI agent.
- **Code Editor**: A coding interface where users can write, test, and execute code snippets.
- **Navigation**: A navigation bar and sidebar for easy access to different sections of the application.
- **Pages**: Various pages including Home, Features, Chat Interface, and Documentation.

### Backend

The backend is implemented in Python and provides the necessary APIs and services for the Jelly AI agent. Key components include:

- **Agent Logic**: The core logic of the Jelly AI agent, including tools and the RAG (Retrieval-Augmented Generation) system.
- **API Routes**: RESTful API routes for chat, code execution, and knowledge retrieval functionalities.
- **Services**: Services for executing code, managing learning capabilities, and handling RAG functionalities.

## Getting Started

### Prerequisites

- Node.js and npm for the frontend
- Python 3.x for the backend
- Docker (optional) for containerized deployment

### Installation

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd jelly-ai-agent
   ```

2. **Frontend Setup**:
   - Navigate to the `frontend` directory:
     ```
     cd frontend
     ```
   - Install dependencies:
     ```
     npm install
     ```

3. **Backend Setup**:
   - Navigate to the `backend` directory:
     ```
     cd ../backend
     ```
   - Install Python dependencies:
     ```
     pip install -r requirements.txt
     ```

### Running the Application

- **Frontend**:
  - Start the frontend development server:
    ```
    npm start
    ```

- **Backend**:
  - Start the backend server:
    ```
    python src/api/server.py
    ```

### Docker Deployment

To run the application using Docker, use the following command:
```
docker-compose up
```

## Usage

Once the application is running, you can access the frontend at `http://localhost:3000`. Interact with the Jelly AI agent through the chat interface and explore the coding functionalities provided.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.