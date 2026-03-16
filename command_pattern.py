#!/usr/bin/env python3
"""Command pattern — execute/undo/redo with command history."""
class Command:
    def execute(self): raise NotImplementedError
    def undo(self): raise NotImplementedError
class AddCommand(Command):
    def __init__(self,doc,text):self.doc=doc;self.text=text
    def execute(self):self.doc.append(self.text)
    def undo(self):self.doc.pop()
class CommandHistory:
    def __init__(self):self.done=[];self.undone=[]
    def execute(self,cmd):cmd.execute();self.done.append(cmd);self.undone.clear()
    def undo(self):
        if not self.done: return False
        cmd=self.done.pop();cmd.undo();self.undone.append(cmd);return True
    def redo(self):
        if not self.undone: return False
        cmd=self.undone.pop();cmd.execute();self.done.append(cmd);return True
def main():
    doc=[];h=CommandHistory()
    h.execute(AddCommand(doc,"hello"));h.execute(AddCommand(doc,"world"))
    print(f"Doc: {doc}");h.undo();print(f"After undo: {doc}")
    h.redo();print(f"After redo: {doc}")
if __name__=="__main__":main()
