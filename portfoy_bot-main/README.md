# portfoy_bot
# Discord Project Portfolio Bot

A Python and SQLite-based portfolio management bot that allows users to easily save, organize, and manage their software projects, tech stacks (skills), and project statuses directly through Discord.

## Features

* **Project Management (CRUD):** Users can add new projects, update existing ones, list their portfolio, and delete entries linked to their Discord ID (`user_id`).
* **Skill Tagging:** Technologies such as `Python`, `SQL`, `API`, and `Discord` can be assigned to projects and viewed in project details.
* **Project Status Tracking:** Tracks the lifecycle of projects using predefined statuses:
  * Prototyping (Prototip Oluşturma)
  * In Development (Geliştirme Aşamasında)
  * Completed (Tamamlandı)
  * Updated (Güncellendi)
  * Abandoned/Unsupported (Bırakılmış/Desteklenmiyor)
* **Links and Descriptions:** Supports storing a repository/live demo link (`url`) and a summary (`description`) for each project.
* **Relational Database Structure:** All data is stored using `sqlite3` across relational tables (`projects`, `skills`, `project_skills`, `status`).

## Tech Stack

* **Language:** Python 3.x
* **Database:** SQLite3 (`sqlite3`)
* **Platform:** Discord (`discord.py`)

## Database Schema

The database consists of 4 relational tables:

1. **`projects`:** Stores project ID, user ID, project name, description, project URL, and status ID.
2. **`skills`:** Stores predefined skill/technology names.
3. **`project_skills`:** Handles the many-to-many relationship between projects and skills.
4. **`status`:** Stores available project progress statuses.

## Installation

Follow these steps to run the project locally:

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd discord-portfolio-bot
   ```

2. **Install the required dependencies:**
   ```bash
   pip install discord.py
   ```

3. **Create the configuration file (`config.py`):**
   Create a `config.py` file in the root directory and define your Discord bot token and database file name:
   ```python
   TOKEN = "YOUR_DISCORD_BOT_TOKEN"
   DATABASE = "portfolio.db"
   ```

4. **Initialize the database and tables:**
   Run the database manager script (`database.py` / `logic.py`) once to create the tables and populate default skills and statuses:
   ```bash
   python database.py
   ```
   *Once you see `"Veri tabanı başarıyla oluşturuldu."` in the console, the database is ready.*

5. **Start the bot:**
   ```bash
   python bot.py
   ```

## Project Structure

```text
├── bot.py          # Discord bot commands and event handlers
├── database.py     # DB_Manager class and SQLite operations
├── config.py       # Bot token and database path settings
└── portfolio.db    # Auto-generated SQLite database file
```

## Contributing

1. Fork the repository.
2. Create a new feature branch (`git checkout -b feature/NewFeature`).
3. Commit your changes (`git commit -m 'Add new feature'`).
4. Push to the branch (`git push origin feature/NewFeature`).
5. Open a Pull Request.

## License

This project is licensed under the [MIT License](LICENSE).
