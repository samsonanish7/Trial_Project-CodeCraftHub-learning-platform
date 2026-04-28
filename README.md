<<<<<<< HEAD
# CodeCraftHub

CodeCraftHub is a simple beginner-friendly REST API project built with **Python** and **Flask**. It helps developers track courses they want to learn by allowing them to create, read, update, and delete course records using HTTP requests. This project stores data in a local JSON file instead of using a database, which makes it easier for beginners to focus on learning the basics of REST APIs. [cite:72][cite:83]

## Project Overview

This project is designed for students and beginner developers who want to understand how a backend API works. Instead of adding database complexity, CodeCraftHub uses a file called `courses.json` to save course data, so you can clearly see how requests change stored information. Flask provides the route handling and JSON response support needed for building a simple API. [cite:83][cite:72]

With this project, you can learn:
- What a REST API is
- How CRUD operations work
- How HTTP methods like GET, POST, PUT, and DELETE are used
- How JSON data is sent and returned
- How backend data can be stored without a database

## Features

- Create a new course
- View all courses
- View one course by ID
- Update an existing course
- Delete a course
- Store data in a JSON file
- Automatically create `courses.json` if it does not exist
- Validate required fields
- Validate allowed status values
- Validate date format (`YYYY-MM-DD`)
- Return clear JSON error messages for common problems

## Technologies Used

- Python
- Flask
- JSON file storage

## Project Structure

```text
codecrafthub/
├── app.py
├── file_handler.py
├── courses.json
├── requirements.txt
└── README.md
```

### File Explanation

- `app.py` - Main Flask application with all API routes
- `file_handler.py` - Helper file for reading and writing `courses.json`
- `courses.json` - Stores all course data
- `requirements.txt` - Lists Python package dependen
=======
# Trial_Project-CodeCraftHub-learning-platform
This describes a beginner backend project where you build a small REST API that can create, read, update, and delete records without using MySQL or MongoDB; instead, the data is saved in a local JSON file on disk.
>>>>>>> 102207d80488707e2b73d73e34c5aeabffe1a372
