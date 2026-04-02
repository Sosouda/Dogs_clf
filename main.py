from database import init_db
from ui import start_app, manual_export


def main():
    init_db()
    start_app()
    #manual_export('./Dogs.db','cv_feedback','feedback.csv') #экспорт фидбека из бд в цсв

if __name__ == '__main__':
    main()

