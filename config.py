from pathlib import Path


def load_env():
    config = {}
    env_path = Path(__file__).resolve().parent / ".env"

    with open(env_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line == "" or line.startswith("#"):
                continue

            key, value = line.split("=", 1)
            config[key] = value

    return config


ENV = load_env()


DB_CONFIG = {
    "host": ENV.get("DB_HOST", "localhost"),
    "user": ENV.get("DB_USER", "root"),
    "password": ENV.get("DB_PASSWORD", ""),
    "database": ENV.get("DB_NAME", "resume_matcher"),
    "charset": ENV.get("DB_CHARSET", "utf8mb4"),
}