class Excelreader:
    @staticmethod
    def readFromExcel():
        print("Reading from Excel")

class MySQLDBConnection:
    @staticmethod
    def readMySQLFile():
        print("Read from SQL")

class TC1:
    def run(self):
        Excelreader.readFromExcel()
        MySQLDBConnection.readMySQLFile()
        print("Test Case 1")

class TC2:
    def run(self):
        Excelreader.readFromExcel()
        MySQLDBConnection.readMySQLFile()
        print("Hi")

tc1= TC1()
tc1.run()
tc2= TC2()
tc2.run()