from sqlalchemy import create_engine


engine = create_engine('sqlite:///:memory:')
connection = engine.connect()
print("hello, SQLAlchemy!")
connection.close()