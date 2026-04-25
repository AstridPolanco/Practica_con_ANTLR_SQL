# Generated from c:/Users/HP BLUE/Desktop/Tareas/Tarea/Query.g4/Query.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .QueryParser import QueryParser
else:
    from QueryParser import QueryParser

# This class defines a complete generic visitor for a parse tree produced by QueryParser.

class QueryVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by QueryParser#start.
    def visitStart(self, ctx:QueryParser.StartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QueryParser#select.
    def visitSelect(self, ctx:QueryParser.SelectContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QueryParser#join_part.
    def visitJoin_part(self, ctx:QueryParser.Join_partContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QueryParser#where_part.
    def visitWhere_part(self, ctx:QueryParser.Where_partContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QueryParser#condicion.
    def visitCondicion(self, ctx:QueryParser.CondicionContext):
        return self.visitChildren(ctx)



del QueryParser