from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def render(self):
        pass

class CheckBox(ABC):
    @abstractmethod
    def render(self):
        pass

class LightButton(Button):
    def render(self):
        print("Rendering Light Button")
    
class LightCheckBox(CheckBox):
    def render(self):
        print("Rendering Light CheckBox")
    
class DarkButton(Button):
    def render(self):
        print("Rendering Dark Button")
    
class DarkCheckBox(CheckBox):
    def render(self):
        print("Rendering Dark CheckBox")
    
class UIElementFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass 
    @abstractmethod
    def create_checkbox(self) -> CheckBox:
        pass

class LightThemeFactory(UIElementFactory):
    def create_button(self):
        return LightButton()
    def create_checkbox(self):
        return LightCheckBox()
    
class DarkThemeFactory(UIElementFactory):
    def create_button(self):
        return DarkButton()
    def create_checkbox(self):
        return DarkCheckBox()
    
def render_ui(factory : UIElementFactory):
    btn = factory.create_button()
    chkbox = factory.create_checkbox()
    btn.render()
    chkbox.render()

print("Rendering Light Theme")
render_ui(LightThemeFactory())

print("Rendering Dark Theme")
render_ui(DarkThemeFactory())



