class Observer:
    block_observers = []
    blocks_want_be_observed = []

    gameControllerListener = None

    @staticmethod
    def add_game_controller(gameController):
        Observer.gameControllerListener = gameController

    @staticmethod
    def insert_block_observer(interested):
        Observer.block_observers.append(interested)

    @staticmethod
    def insert_block_want_be_observed(block):
        Observer.blocks_want_be_observed.append(block)

    @staticmethod
    def block_alert(block_marked:str, pos:tuple):
        for ob in Observer.block_observers:
            ob.alert(block_marked, pos)

    @staticmethod
    def reset_blocks():
        for block in  Observer.blocks_want_be_observed:
            block.reset()

    @staticmethod
    def increaseWinPoints(mark:str):
        if mark == 'x' and Observer.gameControllerListener is not None:
            Observer.gameControllerListener.increaseWinX()
        elif mark == 'o' and Observer.gameControllerListener is not None:
            Observer.gameControllerListener.increaseWinO()
