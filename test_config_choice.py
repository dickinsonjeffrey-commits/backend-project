from backend_api import create_app


def main():
    app = create_app("testing")
    print("TESTING flag in testing app:", app.config["TESTING"])
    print("DB URI in testing app:", app.config["SQLALCHEMY_DATABASE_URI"])


if __name__ == "__main__":
    main()