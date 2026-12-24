from abc import ABC, abstractmethod


class DBInterface(ABC):

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass


class Oracle(DBInterface):

    def connect(self):
        print("Connecting to Oracle Database...")

    def disconnect(self):
        print("Disconnecting to Oracle Database...")


class Sybase(DBInterface):

    def connect(self):
        print("Connecting to Sybase Database...")

    def disconnect(self):
        print("Disconnecting to Sybase Database...")


dbname = input("Enter Database Name:")

classname = globals()[dbname]

x = classname()

x.connect()
x.disconnect()

# dbname = input('Enter Database Name:')

# if dbname == 'Oracle':
#     x = Oracle()

# elif dbname == 'Sybase':
#     x = Sybase()

# else:
#     print('Invalid Database')
#     x = None

# if x is not None:
#     x.connect()
#     x.disconnect()