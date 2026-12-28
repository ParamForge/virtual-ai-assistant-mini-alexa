import datetime

def get_current_date():

    current_time = datetime.datetime.now()
    formatted_date = current_time.strftime("%A, %d %B %Y")
    return formatted_date

def get_current_time():

    current_time = datetime.datetime.now()
    formatted_time = current_time.strftime("%I:%M:%S %p")
    return formatted_time
