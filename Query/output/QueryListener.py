# Generated from c:/Users/HP BLUE/Desktop/Tareas/Tarea/Query.g4/Query.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .QueryParser import QueryParser
else:
    from QueryParser import QueryParser

# This class defines a complete listener for a parse tree produced by QueryParser.
class QueryListener(ParseTreeListener):

    # Enter a parse tree produced by QueryParser#start.
    def enterStart(self, ctx:QueryParser.StartContext):
        pass

    # Exit a parse tree produced by QueryParser#start.
    def exitStart(self, ctx:QueryParser.StartContext):
        pass


    # Enter a parse tree produced by QueryParser#select.
    def enterSelect(self, ctx:QueryParser.SelectContext):
        pass

    # Exit a parse tree produced by QueryParser#select.
    def exitSelect(self, ctx:QueryParser.SelectContext):
        pass


    # Enter a parse tree produced by QueryParser#join_part.
    def enterJoin_part(self, ctx:QueryParser.Join_partContext):
        pass

    # Exit a parse tree produced by QueryParser#join_part.
    def exitJoin_part(self, ctx:QueryParser.Join_partContext):
        pass


    # Enter a parse tree produced by QueryParser#where_part.
    def enterWhere_part(self, ctx:QueryParser.Where_partContext):
        pass

    # Exit a parse tree produced by QueryParser#where_part.
    def exitWhere_part(self, ctx:QueryParser.Where_partContext):
        pass


    # Enter a parse tree produced by QueryParser#condicion.
    def enterCondicion(self, ctx:QueryParser.CondicionContext):
        pass

    # Exit a parse tree produced by QueryParser#condicion.
    def exitCondicion(self, ctx:QueryParser.CondicionContext):
        pass



del QueryParser