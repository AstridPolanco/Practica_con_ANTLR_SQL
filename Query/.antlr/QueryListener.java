// Generated from c:/Users/HP BLUE/Desktop/Tareas/Tarea/Query.g4/Query.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.tree.ParseTreeListener;

/**
 * This interface defines a complete listener for a parse tree produced by
 * {@link QueryParser}.
 */
public interface QueryListener extends ParseTreeListener {
	/**
	 * Enter a parse tree produced by {@link QueryParser#start}.
	 * @param ctx the parse tree
	 */
	void enterStart(QueryParser.StartContext ctx);
	/**
	 * Exit a parse tree produced by {@link QueryParser#start}.
	 * @param ctx the parse tree
	 */
	void exitStart(QueryParser.StartContext ctx);
	/**
	 * Enter a parse tree produced by {@link QueryParser#select}.
	 * @param ctx the parse tree
	 */
	void enterSelect(QueryParser.SelectContext ctx);
	/**
	 * Exit a parse tree produced by {@link QueryParser#select}.
	 * @param ctx the parse tree
	 */
	void exitSelect(QueryParser.SelectContext ctx);
	/**
	 * Enter a parse tree produced by {@link QueryParser#where}.
	 * @param ctx the parse tree
	 */
	void enterWhere(QueryParser.WhereContext ctx);
	/**
	 * Exit a parse tree produced by {@link QueryParser#where}.
	 * @param ctx the parse tree
	 */
	void exitWhere(QueryParser.WhereContext ctx);
	/**
	 * Enter a parse tree produced by {@link QueryParser#condicion}.
	 * @param ctx the parse tree
	 */
	void enterCondicion(QueryParser.CondicionContext ctx);
	/**
	 * Exit a parse tree produced by {@link QueryParser#condicion}.
	 * @param ctx the parse tree
	 */
	void exitCondicion(QueryParser.CondicionContext ctx);
}