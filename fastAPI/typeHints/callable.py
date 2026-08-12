class DevConfig:
    database="sqlite.db"
    debug=True

class TestConfig:
    database="text.db"
    debug=True

class ProdConfig:
    database="mysql://food_app"
    debug=False


    #step 2: define a config factory(callable)

def get_config(environment):
    if environment=="dev":
        return DevConfig()
    elif environment=="test":
        return TestConfig()
    else:
        return ProdConfig()
    
env="dev"
config=get_config(env)
print(config.database)
print(config.debug)

#python -m venv venv   -> creates a folder named . vene with a fresh python

# venv/Scripts/activate -> tells your  computer "use the private box"
#pip install requests  -> puts the library only in the private box
#deactivate ->  put you back inot the global kitchen