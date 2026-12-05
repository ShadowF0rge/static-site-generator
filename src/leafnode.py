from htmlnode import *


class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict[str, str] | None = None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.tag is None:
            return self.value

        if self.tag == "img":
            props = self.props_to_html()
            return f"<img{props} />"

        props = self.props_to_html()
        return f"<{self.tag}{props}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"{self.tag}, {self.value}, {self.props}"


    

