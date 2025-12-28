def format_response(data):
    # Formats the response data for consistency
    return {
        "status": "success",
        "data": data
    }

def handle_error(error_message):
    # Handles errors and returns a standardized error response
    return {
        "status": "error",
        "message": error_message
    }

def validate_input(input_data, required_fields):
    # Validates input data against required fields
    for field in required_fields:
        if field not in input_data:
            return False, f"Missing required field: {field}"
    return True, "Validation successful"

def log_event(event_message):
    # Logs events for monitoring and debugging
    print(f"Event: {event_message}")  # Replace with a proper logging mechanism in production

def parse_query_params(query_params):
    # Parses query parameters from a request
    return {key: value for key, value in query_params.items()}