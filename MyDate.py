class MyDate:
    MONTHS = ["Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun", "Iyul", "Avgust", "Sentyabr", "Oktyabr", "Noyabr", "Dekabr"]
    DAY_IN_MONTHS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def __init__(self, day, month, year):
        self.__day = day
        self.__month = month
        self.__year = year        

    def isLeapYear(self, year):
        if (year % 4 == 0 and year % 100 != 0) or (year % 4 == 0 and year % 100 == 0 and year % 400 == 0):
            return True
        else:
            False

    def isValidDate(self, day, month, year):
        if not (1 <= day <= 31 and 1 <= month <= 12 and 1 <= year <= 9999):
            return False

        days = self.DAY_IN_MONTHS[month - 1]

        if month == 2 and self.isLeapYear(year):
            days = 29

        return day <= days
        
    def setDate(self, day, month, year):
        self.__day = day
        self.__month = month
        self.__year = year

        if not (1 <= day <= 31 and 1 <= month <= 12 and 1 <= year <= 9999):
            return False

        days = self.DAY_IN_MONTHS[month - 1]

        if month == 2 and self.isLeapYear(year):
            days = 29

        return day <= days

    def nextDay(self):
        self.__day += 1

        days = self.DAY_IN_MONTHS[self.__month - 1]

        if self.__month == 2 and self.isLeapYear(self.__year):
            days = 29

        if self.__day > days:
            self.__day = 1
            self.__month += 1

            if self.__month > 12:
                self.__month = 1
                self.__year += 1

        return self
    
    def previousDay(self):
        self.__day -= 1

        if self.__day < 1:
            self.__month -= 1

            if self.__month < 1:
                self.__month = 12
                self.__year -= 1

            self.__day = self.DAY_IN_MONTHS[self.__month - 1]

            if self.__month == 2 and self.isLeapYear(self.__year):
                self.__day = 29

        return self
    
    def nextMonth(self):
        self.__month += 1

        if self.__month > 12:
            self.__month = 1
            self.__year += 1

        days = self.DAY_IN_MONTHS[self.__month - 1]

        if self.__month == 2 and self.isLeapYear(self.__year):
            days = 29

        if self.__day > days:
            self.__day = days

        return self

    def previousMonth(self):
        self.__month -= 1

        if self.__month < 1:
            self.__month = 12
            self.__year -= 1

        days = self.DAY_IN_MONTHS[self.__month - 1]

        if self.__month == 2 and self.isLeapYear(self.__year):
            days = 29

        if self.__day > days:
            self.__day = days

        return self

    def nextYear(self):
        self.__year += 1

        if self.__month == 2 and self.__day == 29 and not self.isLeapYear(self.__year):
            self.__day = 28

        return self

    def previousYear(self):
        self.__year -= 1

        if self.__month == 2 and self.__day == 29 and not self.isLeapYear(self.__year):
            self.__day = 28

        return self

    
    def __str__(self):
        self.__month = self.MONTHS[self.__month - 1]
        return f"{self.__day}-{self.__month} {self.__year}-yil"