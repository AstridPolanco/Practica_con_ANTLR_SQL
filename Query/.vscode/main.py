from antlr4 import *
from output.QueryLexer import QueryLexer
from output.QueryParser import QueryParser
from output.QueryVisitor import QueryVisitor

class AnalizadorSQL(QueryVisitor):
    def visitQuery(self, ctx):
        print("==> [SQL LOG]: Consulta detectada correctamente.")
        return self.visitChildren(ctx)

    def visitJoin_part(self, ctx):
        print(f"==> [SQL LOG]: Se detectó un JOIN con la tabla: {ctx.tabla().getText()}")
        return self.visitChildren(ctx)

    def visitWhere_part(self, ctx):
        print("==> [SQL LOG]: Filtrando resultados con cláusula WHERE.")
        return self.visitChildren(ctx)

def ejecutar():
    print("--- INICIANDO ANALIZADOR SQL ---")
    input_stream = FileStream("input.txt", encoding='utf-8')
    lexer = QueryLexer(input_stream)
    tokens = CommonTokenStream(lexer)
    parser = QueryParser(tokens)
    
    # La regla inicial es 'start'
    tree = parser.start()
    
    visitor = AnalizadorSQL()
    visitor.visit(tree)
    print("--- PROCESO COMPLETADO ---")

if __name__ == '__main__':
    ejecutar()