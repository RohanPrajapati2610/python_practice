import logging

## logging settings

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s-%(name)s-%(levelname)s-%(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler("app1.log"),
        logging.StreamHandler()
    ]
)

logger=logging.getLogger("Arithmethic app")

def add(a,b):
    result=a+b
    logger.debug(f"adding {a}+{b} ={result}")
    return result

def subs(a,b):
    result=a-b
    logger.debug(f"substracting {a}-{b}={result}")
    return result

def mul(a,b):
    result=a*b
    logger.debug(f"multiplication {a}*{b}={result}")
    return result

def divide(a,b):
    try:
        result=a/b
        logger.debug(f"dividing {a}/{b}={result}")
        return result
    except ZeroDivisionError:
        logger.error("division by zero erroe")
        return None
    
add(10,15)
subs(15,10)
mul(10,20)
divide(20,10)