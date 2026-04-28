
from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

# Name of the JSON file used to store course data
DATA_FILE = "courses.json"

# Allowed values for the course status field
ALLOWED_STATUSES = ["Not Started", "In Progress", "Completed"]


# -----------------------------
# Helper function: create file if missing
# -----------------------------
def initialize_data_file():
    """
    Create courses.json automatically if it does not exist.
    The file will start with an empty list of courses.
    """
    if not os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump({"courses": []}, file, indent=4)
        except OSError as e:
            print(f"Error creating data file: {e}")


# -----------------------------
# Helper function: read data from JSON file
# -----------------------------
def load_courses():
    """
    Read course data from courses.json.
    Returns a Python dictionary like: {"courses": [...]}

    Raises:
        IOError: if file cannot be read
        ValueError: if JSON content is invalid
    """
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        # If file is missing for any reason, create it and return empty data
        initialize_data_file()
        return {"courses": []}
    except json.JSONDecodeError:
        raise ValueError("The courses.json file contains invalid JSON.")
    except OSError as e:
        raise IOError(f"Error reading file: {str(e)}")


# -----------------------------
# Helper function: write data to JSON file
# -----------------------------
def save_courses(data):
    """
    Save the updated course data back to courses.json.

    Raises:
        IOError: if file cannot be written
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError as e:
        raise IOError(f"Error writing file: {str(e)}")


# -----------------------------
# Helper function: generate next course ID
# -----------------------------
def get_next_id(courses):
    """
    Generate the next course ID.
    IDs start from 1 and increase by 1.
    """
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1


# -----------------------------
# Helper function: validate course input
# -----------------------------
def validate_course_data(data):
    """
    Validate incoming course data for required fields, date format, and status.

    Returns:
        None if valid
        Error message string if invalid
    """
    required_fields = ["name", "description", "target_date", "status"]

    # Check if request body exists
    if not data:
        return "Request body must contain JSON data."

    # Check for missing required fields
    for field in required_fields:
        if field not in data or str(data[field]).strip() == "":
            return f"Missing required field: {field}"

    # Check status value
    if data["status"] not in ALLOWED_STATUSES:
        return f"Invalid status. Allowed values are: {', '.join(ALLOWED_STATUSES)}"

    # Check date format
    try:
        datetime.strptime(data["target_date"], "%Y-%m-%d")
    except ValueError:
        return "Invalid target_date format. Use YYYY-MM-DD."

    return None


# -----------------------------
# Route: Home
# -----------------------------
@app.route("/")
def home():
    """
    Simple welcome route so users know the API is running.
    """
    return jsonify({
        "message": "Welcome to CodeCraftHub API",
        "endpoints": {
            "POST /api/courses": "Add a new course",
            "GET /api/courses": "Get all courses",
            "GET /api/courses/<id>": "Get one course",
            "PUT /api/courses/<id>": "Update a course",
            "DELETE /api/courses/<id>": "Delete a course"
        }
    }), 200


# -----------------------------
# Route: Create a new course
# -----------------------------
@app.route("/api/courses", methods=["POST"])
def create_course():
    """
    Add a new course to the JSON file.
    """
    try:
        data = request.get_json()
        error = validate_course_data(data)

        if error:
            return jsonify({"error": error}), 400

        file_data = load_courses()
        courses = file_data["courses"]

        new_course = {
            "id": get_next_id(courses),
            "name": data["name"].strip(),
            "description": data["description"].strip(),
            "target_date": data["target_date"],
            "status": data["status"],
            "created_at": datetime.utcnow().isoformat() + "Z"
        }

        courses.append(new_course)
        save_courses(file_data)

        return jsonify({
            "message": "Course created successfully.",
            "course": new_course
        }), 201

    except ValueError as e:
        return jsonify({"error": str(e)}), 500
    except IOError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


# -----------------------------
# Route: Get course statistics
# -----------------------------
@app.route("/api/courses/stats", methods=["GET"])
def get_course_stats():
    """
    Return statistics about all courses:
    - Total number of courses
    - Number of courses by status
    """
    try:
        file_data = load_courses()
        courses = file_data["courses"]

        # Count total courses
        total_courses = len(courses)

        # Count courses by status
        stats = {
            "Not Started": 0,
            "In Progress": 0,
            "Completed": 0
        }

        for course in courses:
            status = course.get("status")
            if status in stats:
                stats[status] += 1

        return jsonify({
            "total_courses": total_courses,
            "status_breakdown": stats
        }), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 500
    except IOError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

# -----------------------------
# Route: Get all courses
# -----------------------------
@app.route("/api/courses", methods=["GET"])
def get_all_courses():
    """
    Return all courses from the JSON file.
    """
    try:
        file_data = load_courses()
        return jsonify({
            "count": len(file_data["courses"]),
            "courses": file_data["courses"]
        }), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 500
    except IOError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


# -----------------------------
# Route: Get one specific course
# -----------------------------
@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """
    Return one course by its ID.
    """
    try:
        file_data = load_courses()
        courses = file_data["courses"]

        course = next((course for course in courses if course["id"] == course_id), None)

        if not course:
            return jsonify({"error": "Course not found."}), 404

        return jsonify(course), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 500
    except IOError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


# -----------------------------
# Route: Update a course
# -----------------------------
@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """
    Update an existing course by ID.
    """
    try:
        data = request.get_json()
        error = validate_course_data(data)

        if error:
            return jsonify({"error": error}), 400

        file_data = load_courses()
        courses = file_data["courses"]

        course = next((course for course in courses if course["id"] == course_id), None)

        if not course:
            return jsonify({"error": "Course not found."}), 404

        # Update the course fields
        course["name"] = data["name"].strip()
        course["description"] = data["description"].strip()
        course["target_date"] = data["target_date"]
        course["status"] = data["status"]

        save_courses(file_data)

        return jsonify({
            "message": "Course updated successfully.",
            "course": course
        }), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 500
    except IOError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


# -----------------------------
# Route: Delete a course
# -----------------------------
@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """
    Delete a course by ID.
    """
    try:
        file_data = load_courses()
        courses = file_data["courses"]

        course = next((course for course in courses if course["id"] == course_id), None)

        if not course:
            return jsonify({"error": "Course not found."}), 404

        # Remove the course from the list
        file_data["courses"] = [c for c in courses if c["id"] != course_id]
        save_courses(file_data)

        return jsonify({
            "message": f"Course with id {course_id} deleted successfully."
        }), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 500
    except IOError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


# -----------------------------
# Run the Flask app
# -----------------------------
if __name__ == "__main__":
    # Make sure the JSON file exists before starting the server
    initialize_data_file()

    # Run the app in debug mode for easier development
    app.run(debug=True)