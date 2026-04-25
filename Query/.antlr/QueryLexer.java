// Generated from c:/Users/HP BLUE/Desktop/Tareas/Tarea/Query.g4/Query.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.Lexer;
import org.antlr.v4.runtime.CharStream;
import org.antlr.v4.runtime.Token;
import org.antlr.v4.runtime.TokenStream;
import org.antlr.v4.runtime.*;
import org.antlr.v4.runtime.atn.*;
import org.antlr.v4.runtime.dfa.DFA;
import org.antlr.v4.runtime.misc.*;

@SuppressWarnings({"all", "warnings", "unchecked", "unused", "cast", "CheckReturnValue", "this-escape"})
public class QueryLexer extends Lexer {
	static { RuntimeMetaData.checkVersion("4.13.1", RuntimeMetaData.VERSION); }

	protected static final DFA[] _decisionToDFA;
	protected static final PredictionContextCache _sharedContextCache =
		new PredictionContextCache();
	public static final int
		T__0=1, T__1=2, T__2=3, SELECT=4, FROM=5, WHERE=6, AS=7, JOIN=8, INNER=9, 
		ON=10, LOGICO=11, OPERADOR=12, ID=13, INT=14, WS=15;
	public static String[] channelNames = {
		"DEFAULT_TOKEN_CHANNEL", "HIDDEN"
	};

	public static String[] modeNames = {
		"DEFAULT_MODE"
	};

	private static String[] makeRuleNames() {
		return new String[] {
			"T__0", "T__1", "T__2", "SELECT", "FROM", "WHERE", "AS", "JOIN", "INNER", 
			"ON", "LOGICO", "OPERADOR", "ID", "INT", "WS"
		};
	}
	public static final String[] ruleNames = makeRuleNames();

	private static String[] makeLiteralNames() {
		return new String[] {
			null, "'*'", "','", "'.'"
		};
	}
	private static final String[] _LITERAL_NAMES = makeLiteralNames();
	private static String[] makeSymbolicNames() {
		return new String[] {
			null, null, null, null, "SELECT", "FROM", "WHERE", "AS", "JOIN", "INNER", 
			"ON", "LOGICO", "OPERADOR", "ID", "INT", "WS"
		};
	}
	private static final String[] _SYMBOLIC_NAMES = makeSymbolicNames();
	public static final Vocabulary VOCABULARY = new VocabularyImpl(_LITERAL_NAMES, _SYMBOLIC_NAMES);

	/**
	 * @deprecated Use {@link #VOCABULARY} instead.
	 */
	@Deprecated
	public static final String[] tokenNames;
	static {
		tokenNames = new String[_SYMBOLIC_NAMES.length];
		for (int i = 0; i < tokenNames.length; i++) {
			tokenNames[i] = VOCABULARY.getLiteralName(i);
			if (tokenNames[i] == null) {
				tokenNames[i] = VOCABULARY.getSymbolicName(i);
			}

			if (tokenNames[i] == null) {
				tokenNames[i] = "<INVALID>";
			}
		}
	}

	@Override
	@Deprecated
	public String[] getTokenNames() {
		return tokenNames;
	}

	@Override

	public Vocabulary getVocabulary() {
		return VOCABULARY;
	}


	public QueryLexer(CharStream input) {
		super(input);
		_interp = new LexerATNSimulator(this,_ATN,_decisionToDFA,_sharedContextCache);
	}

	@Override
	public String getGrammarFileName() { return "Query.g4"; }

	@Override
	public String[] getRuleNames() { return ruleNames; }

	@Override
	public String getSerializedATN() { return _serializedATN; }

	@Override
	public String[] getChannelNames() { return channelNames; }

	@Override
	public String[] getModeNames() { return modeNames; }

	@Override
	public ATN getATN() { return _ATN; }

	public static final String _serializedATN =
		"\u0004\u0000\u000f\u0096\u0006\uffff\uffff\u0002\u0000\u0007\u0000\u0002"+
		"\u0001\u0007\u0001\u0002\u0002\u0007\u0002\u0002\u0003\u0007\u0003\u0002"+
		"\u0004\u0007\u0004\u0002\u0005\u0007\u0005\u0002\u0006\u0007\u0006\u0002"+
		"\u0007\u0007\u0007\u0002\b\u0007\b\u0002\t\u0007\t\u0002\n\u0007\n\u0002"+
		"\u000b\u0007\u000b\u0002\f\u0007\f\u0002\r\u0007\r\u0002\u000e\u0007\u000e"+
		"\u0001\u0000\u0001\u0000\u0001\u0001\u0001\u0001\u0001\u0002\u0001\u0002"+
		"\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003"+
		"\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003"+
		"\u0003\u00032\b\u0003\u0001\u0004\u0001\u0004\u0001\u0004\u0001\u0004"+
		"\u0001\u0004\u0001\u0004\u0001\u0004\u0001\u0004\u0003\u0004<\b\u0004"+
		"\u0001\u0005\u0001\u0005\u0001\u0005\u0001\u0005\u0001\u0005\u0001\u0005"+
		"\u0001\u0005\u0001\u0005\u0001\u0005\u0001\u0005\u0003\u0005H\b\u0005"+
		"\u0001\u0006\u0001\u0006\u0001\u0006\u0001\u0006\u0003\u0006N\b\u0006"+
		"\u0001\u0007\u0001\u0007\u0001\u0007\u0001\u0007\u0001\u0007\u0001\u0007"+
		"\u0001\u0007\u0001\u0007\u0003\u0007X\b\u0007\u0001\b\u0001\b\u0001\b"+
		"\u0001\b\u0001\b\u0001\b\u0001\b\u0001\b\u0001\b\u0001\b\u0003\bd\b\b"+
		"\u0001\t\u0001\t\u0001\t\u0001\t\u0003\tj\b\t\u0001\n\u0001\n\u0001\n"+
		"\u0001\n\u0001\n\u0001\n\u0001\n\u0001\n\u0001\n\u0001\n\u0003\nv\b\n"+
		"\u0001\u000b\u0001\u000b\u0001\u000b\u0001\u000b\u0001\u000b\u0001\u000b"+
		"\u0001\u000b\u0001\u000b\u0001\u000b\u0001\u000b\u0003\u000b\u0082\b\u000b"+
		"\u0001\f\u0001\f\u0005\f\u0086\b\f\n\f\f\f\u0089\t\f\u0001\r\u0004\r\u008c"+
		"\b\r\u000b\r\f\r\u008d\u0001\u000e\u0004\u000e\u0091\b\u000e\u000b\u000e"+
		"\f\u000e\u0092\u0001\u000e\u0001\u000e\u0000\u0000\u000f\u0001\u0001\u0003"+
		"\u0002\u0005\u0003\u0007\u0004\t\u0005\u000b\u0006\r\u0007\u000f\b\u0011"+
		"\t\u0013\n\u0015\u000b\u0017\f\u0019\r\u001b\u000e\u001d\u000f\u0001\u0000"+
		"\u0005\u0002\u0000<<>>\u0002\u0000AZaz\u0004\u000009AZ__az\u0001\u0000"+
		"09\u0003\u0000\t\n\r\r  \u00a7\u0000\u0001\u0001\u0000\u0000\u0000\u0000"+
		"\u0003\u0001\u0000\u0000\u0000\u0000\u0005\u0001\u0000\u0000\u0000\u0000"+
		"\u0007\u0001\u0000\u0000\u0000\u0000\t\u0001\u0000\u0000\u0000\u0000\u000b"+
		"\u0001\u0000\u0000\u0000\u0000\r\u0001\u0000\u0000\u0000\u0000\u000f\u0001"+
		"\u0000\u0000\u0000\u0000\u0011\u0001\u0000\u0000\u0000\u0000\u0013\u0001"+
		"\u0000\u0000\u0000\u0000\u0015\u0001\u0000\u0000\u0000\u0000\u0017\u0001"+
		"\u0000\u0000\u0000\u0000\u0019\u0001\u0000\u0000\u0000\u0000\u001b\u0001"+
		"\u0000\u0000\u0000\u0000\u001d\u0001\u0000\u0000\u0000\u0001\u001f\u0001"+
		"\u0000\u0000\u0000\u0003!\u0001\u0000\u0000\u0000\u0005#\u0001\u0000\u0000"+
		"\u0000\u00071\u0001\u0000\u0000\u0000\t;\u0001\u0000\u0000\u0000\u000b"+
		"G\u0001\u0000\u0000\u0000\rM\u0001\u0000\u0000\u0000\u000fW\u0001\u0000"+
		"\u0000\u0000\u0011c\u0001\u0000\u0000\u0000\u0013i\u0001\u0000\u0000\u0000"+
		"\u0015u\u0001\u0000\u0000\u0000\u0017\u0081\u0001\u0000\u0000\u0000\u0019"+
		"\u0083\u0001\u0000\u0000\u0000\u001b\u008b\u0001\u0000\u0000\u0000\u001d"+
		"\u0090\u0001\u0000\u0000\u0000\u001f \u0005*\u0000\u0000 \u0002\u0001"+
		"\u0000\u0000\u0000!\"\u0005,\u0000\u0000\"\u0004\u0001\u0000\u0000\u0000"+
		"#$\u0005.\u0000\u0000$\u0006\u0001\u0000\u0000\u0000%&\u0005S\u0000\u0000"+
		"&\'\u0005E\u0000\u0000\'(\u0005L\u0000\u0000()\u0005E\u0000\u0000)*\u0005"+
		"C\u0000\u0000*2\u0005T\u0000\u0000+,\u0005s\u0000\u0000,-\u0005e\u0000"+
		"\u0000-.\u0005l\u0000\u0000./\u0005e\u0000\u0000/0\u0005c\u0000\u0000"+
		"02\u0005t\u0000\u00001%\u0001\u0000\u0000\u00001+\u0001\u0000\u0000\u0000"+
		"2\b\u0001\u0000\u0000\u000034\u0005F\u0000\u000045\u0005R\u0000\u0000"+
		"56\u0005O\u0000\u00006<\u0005M\u0000\u000078\u0005f\u0000\u000089\u0005"+
		"r\u0000\u00009:\u0005o\u0000\u0000:<\u0005m\u0000\u0000;3\u0001\u0000"+
		"\u0000\u0000;7\u0001\u0000\u0000\u0000<\n\u0001\u0000\u0000\u0000=>\u0005"+
		"W\u0000\u0000>?\u0005H\u0000\u0000?@\u0005E\u0000\u0000@A\u0005R\u0000"+
		"\u0000AH\u0005E\u0000\u0000BC\u0005w\u0000\u0000CD\u0005h\u0000\u0000"+
		"DE\u0005e\u0000\u0000EF\u0005r\u0000\u0000FH\u0005e\u0000\u0000G=\u0001"+
		"\u0000\u0000\u0000GB\u0001\u0000\u0000\u0000H\f\u0001\u0000\u0000\u0000"+
		"IJ\u0005A\u0000\u0000JN\u0005S\u0000\u0000KL\u0005a\u0000\u0000LN\u0005"+
		"s\u0000\u0000MI\u0001\u0000\u0000\u0000MK\u0001\u0000\u0000\u0000N\u000e"+
		"\u0001\u0000\u0000\u0000OP\u0005J\u0000\u0000PQ\u0005O\u0000\u0000QR\u0005"+
		"I\u0000\u0000RX\u0005N\u0000\u0000ST\u0005j\u0000\u0000TU\u0005o\u0000"+
		"\u0000UV\u0005i\u0000\u0000VX\u0005n\u0000\u0000WO\u0001\u0000\u0000\u0000"+
		"WS\u0001\u0000\u0000\u0000X\u0010\u0001\u0000\u0000\u0000YZ\u0005I\u0000"+
		"\u0000Z[\u0005N\u0000\u0000[\\\u0005N\u0000\u0000\\]\u0005E\u0000\u0000"+
		"]d\u0005R\u0000\u0000^_\u0005i\u0000\u0000_`\u0005n\u0000\u0000`a\u0005"+
		"n\u0000\u0000ab\u0005e\u0000\u0000bd\u0005r\u0000\u0000cY\u0001\u0000"+
		"\u0000\u0000c^\u0001\u0000\u0000\u0000d\u0012\u0001\u0000\u0000\u0000"+
		"ef\u0005O\u0000\u0000fj\u0005N\u0000\u0000gh\u0005o\u0000\u0000hj\u0005"+
		"n\u0000\u0000ie\u0001\u0000\u0000\u0000ig\u0001\u0000\u0000\u0000j\u0014"+
		"\u0001\u0000\u0000\u0000kl\u0005A\u0000\u0000lm\u0005N\u0000\u0000mv\u0005"+
		"D\u0000\u0000no\u0005a\u0000\u0000op\u0005n\u0000\u0000pv\u0005d\u0000"+
		"\u0000qr\u0005O\u0000\u0000rv\u0005R\u0000\u0000st\u0005o\u0000\u0000"+
		"tv\u0005r\u0000\u0000uk\u0001\u0000\u0000\u0000un\u0001\u0000\u0000\u0000"+
		"uq\u0001\u0000\u0000\u0000us\u0001\u0000\u0000\u0000v\u0016\u0001\u0000"+
		"\u0000\u0000w\u0082\u0007\u0000\u0000\u0000xy\u0005<\u0000\u0000y\u0082"+
		"\u0005=\u0000\u0000z{\u0005>\u0000\u0000{\u0082\u0005=\u0000\u0000|}\u0005"+
		"=\u0000\u0000}\u0082\u0005=\u0000\u0000~\u007f\u0005!\u0000\u0000\u007f"+
		"\u0082\u0005=\u0000\u0000\u0080\u0082\u0005=\u0000\u0000\u0081w\u0001"+
		"\u0000\u0000\u0000\u0081x\u0001\u0000\u0000\u0000\u0081z\u0001\u0000\u0000"+
		"\u0000\u0081|\u0001\u0000\u0000\u0000\u0081~\u0001\u0000\u0000\u0000\u0081"+
		"\u0080\u0001\u0000\u0000\u0000\u0082\u0018\u0001\u0000\u0000\u0000\u0083"+
		"\u0087\u0007\u0001\u0000\u0000\u0084\u0086\u0007\u0002\u0000\u0000\u0085"+
		"\u0084\u0001\u0000\u0000\u0000\u0086\u0089\u0001\u0000\u0000\u0000\u0087"+
		"\u0085\u0001\u0000\u0000\u0000\u0087\u0088\u0001\u0000\u0000\u0000\u0088"+
		"\u001a\u0001\u0000\u0000\u0000\u0089\u0087\u0001\u0000\u0000\u0000\u008a"+
		"\u008c\u0007\u0003\u0000\u0000\u008b\u008a\u0001\u0000\u0000\u0000\u008c"+
		"\u008d\u0001\u0000\u0000\u0000\u008d\u008b\u0001\u0000\u0000\u0000\u008d"+
		"\u008e\u0001\u0000\u0000\u0000\u008e\u001c\u0001\u0000\u0000\u0000\u008f"+
		"\u0091\u0007\u0004\u0000\u0000\u0090\u008f\u0001\u0000\u0000\u0000\u0091"+
		"\u0092\u0001\u0000\u0000\u0000\u0092\u0090\u0001\u0000\u0000\u0000\u0092"+
		"\u0093\u0001\u0000\u0000\u0000\u0093\u0094\u0001\u0000\u0000\u0000\u0094"+
		"\u0095\u0006\u000e\u0000\u0000\u0095\u001e\u0001\u0000\u0000\u0000\r\u0000"+
		"1;GMWciu\u0081\u0087\u008d\u0092\u0001\u0006\u0000\u0000";
	public static final ATN _ATN =
		new ATNDeserializer().deserialize(_serializedATN.toCharArray());
	static {
		_decisionToDFA = new DFA[_ATN.getNumberOfDecisions()];
		for (int i = 0; i < _ATN.getNumberOfDecisions(); i++) {
			_decisionToDFA[i] = new DFA(_ATN.getDecisionState(i), i);
		}
	}
}