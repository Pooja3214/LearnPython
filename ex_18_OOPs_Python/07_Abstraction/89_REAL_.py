# Python does not have an abstract keyword like Java or C#. Instead, it achieves 
# abstraction primarily through the built-in abc (Abstract Base Classes) module.

from abc import ABC,abstractmethod

class BrowserManager(ABC):

    def start(self):
        pass

    def stop(self):
        print("Stop the execution")

class ChromeBrowser(BrowserManager):
    def start(self):
       print("We are starting the chrome")

browser= ChromeBrowser()
browser.start()
browser.stop()