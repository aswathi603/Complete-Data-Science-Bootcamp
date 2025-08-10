import logging

##Logging setting 
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s-%(name)s-%(levelname)s-%(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler("app1.log"),
        logging.StreamHandler()
    ]
)

logger=logging.getLogger("Arithmetic APP")

def add(a,b):
    res=a+b
    logger.debug(f"Adding {a}+{b} = {res}")
    return res

def sub(a,b):
    res=a-b
    logger.debug(f"Substraction {a}-{b} = {res}")
    return res

def mul(a,b):
    res=a*b
    logger.debug(f"Multiplication {a}*{b} = {res}")
    return res

def div(a,b):
    try:
        res=a/b
        logger.debug(f"Division {a}/{b} = {res}")
        return res
    except ZeroDivisionError:
        logger.error("Division by zero error")
        return None

add(10,15)
sub(15,10)
mul(10,20)
div(20,10)

