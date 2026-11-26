from os import path
from .helper import path_project, user_directory


class Manager:
    def __init__(self, number_arg: int):
        self.main_folder = path_project(number_arg)
        self.static_folder = path.join(self.main_folder, 'client', 'ui', 'static')
        self.config_folder = path.join(user_directory(), '.hivelauncher_cfg')
        self.logs_folder = path.join(self.main_folder, 'client', 'data', 'logs')
        self.cache_folder = path.join(self.main_folder, 'client', 'data', 'cache')

        self.version_build = ""


manager = Manager(1)
