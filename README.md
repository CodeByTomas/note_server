# Note Server

A simple, elegant web-based note-taking application built with Flask and SQLite.

## Overview

Note Server is a lightweight web application that allows users to quickly jot down notes and organize them in a centralized location. Notes are displayed in reverse chronological order (newest first) with timestamps, and can be easily deleted when no longer needed.

## Features

- **Quick Note Creation**: Add notes with a single click
- **Timestamps**: Each note automatically records the date and time it was created
- **Persistent Storage**: Notes are saved in a SQLite database
- **Easy Deletion**: Remove notes individually with the delete button
- **Responsive Design**: Modern Bootstrap-based UI that works on desktop and mobile
- **Hover Effects**: Smooth animations for better user experience

## Tech Stack

- **Backend**: Flask 3.1.2+
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, Bootstrap 5.3.0
- **Python**: 3.12+

## Installation

### Prerequisites

- Python 3.12 or higher
- pip (Python package manager)

### Steps

1. Clone or download this project:
   ```bash
   cd note_server
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

3. The database will be automatically created on first run

## Usage

1. Start the application:
   ```bash
   python main.py
   ```

2. Open your browser and navigate to:
   ```
   uv run http://localhost:5000
   ```

3. **Creating a Note**: Type your note in the input field and click "Post"

4. **Deleting a Note**: Click the "✕" button on any note card to remove it

## Project Structure

```
note_server/
├── main.py                # Main Flask application
├── pyproject.toml         # Project configuration and dependencies
├── README.md              # This file
├── notes.db               # SQLite database (auto-created)
└── templates/
    └── index.html         # Web interface template
```

## API Endpoints

- **GET `/`** - Display all notes and the note creation form
- **POST `/`** - Create a new note
- **GET `/delete/<id>`** - Delete a note by ID

## Database Schema

### Notes Table

| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key, auto-incremented |
| content | String (500 chars max) | The note text content |
| date_created | DateTime | Timestamp when the note was created |

## Configuration

The application runs with the following default settings:

- **Host**: 0.0.0.0 (accessible from any network interface)
- **Port**: 5000
- **Debug Mode**: Enabled
- **Database Path**: `notes.db` (in the project root)

To modify these settings, edit `main.py`:

```python
app.run(host="0.0.0.0", port=5000, debug=True)
```

## Future Enhancements

- User authentication for multi-user support
- Note categories/tags
- Search functionality
- Edit notes
- Export notes to file
- Rich text editor
- Dark mode

## License

This project is open source and available for personal and educational use.

## Troubleshooting

### Port 5000 is already in use
Change the port in `main.py`:
```python
app.run(host="0.0.0.0", port=8000, debug=True)  # Change to different port
```

### Database errors
Delete the `notes.db` file and restart the application. It will create a fresh database.

### Import errors
Ensure all dependencies are installed:
```bash
uv sync
```
