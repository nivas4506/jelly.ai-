"""
Programming Languages Knowledge Base
Contains syntax guides, examples, and quick references for top 20 programming languages
"""

from typing import Dict, List, Optional


class ProgrammingKnowledge:
    """Knowledge base for programming languages"""
    
    def __init__(self):
        self.languages = self._initialize_languages()
    
    def _initialize_languages(self) -> Dict[str, Dict]:
        """Initialize knowledge base with top 20 programming languages"""
        return {
            "python": {
                "name": "Python",
                "paradigm": ["Object-Oriented", "Procedural", "Functional"],
                "use_cases": ["Web Development", "Data Science", "AI/ML", "Automation"],
                "hello_world": 'print("Hello, World!")',
                "variables": "x = 10  # Dynamic typing\nname = 'Python'",
                "functions": "def greet(name):\n    return f'Hello, {name}!'",
                "loops": "for i in range(5):\n    print(i)\n\nwhile x < 10:\n    x += 1",
                "conditions": "if x > 10:\n    print('Greater')\nelif x == 10:\n    print('Equal')\nelse:\n    print('Less')",
                "data_structures": "list = [1, 2, 3]\ndict = {'key': 'value'}\ntuple = (1, 2, 3)\nset = {1, 2, 3}",
                "classes": "class Person:\n    def __init__(self, name):\n        self.name = name\n    def greet(self):\n        return f'Hi, I am {self.name}'",
            },
            
            "javascript": {
                "name": "JavaScript",
                "paradigm": ["Object-Oriented", "Functional", "Event-Driven"],
                "use_cases": ["Web Development", "Frontend", "Backend (Node.js)", "Mobile Apps"],
                "hello_world": 'console.log("Hello, World!");',
                "variables": "let x = 10;\nconst PI = 3.14;\nvar oldStyle = 'legacy';",
                "functions": "function greet(name) {\n    return `Hello, ${name}!`;\n}\n\n// Arrow function\nconst greet = (name) => `Hello, ${name}!`;",
                "loops": "for (let i = 0; i < 5; i++) {\n    console.log(i);\n}\n\narray.forEach(item => console.log(item));",
                "conditions": "if (x > 10) {\n    console.log('Greater');\n} else if (x === 10) {\n    console.log('Equal');\n} else {\n    console.log('Less');\n}",
                "data_structures": "const array = [1, 2, 3];\nconst object = { key: 'value' };\nconst set = new Set([1, 2, 3]);\nconst map = new Map();",
                "classes": "class Person {\n    constructor(name) {\n        this.name = name;\n    }\n    greet() {\n        return `Hi, I am ${this.name}`;\n    }\n}",
            },
            
            "java": {
                "name": "Java",
                "paradigm": ["Object-Oriented"],
                "use_cases": ["Enterprise Applications", "Android Development", "Web Services"],
                "hello_world": 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello, World!");\n    }\n}',
                "variables": "int x = 10;\nString name = \"Java\";\ndouble pi = 3.14;\nboolean flag = true;",
                "functions": "public int add(int a, int b) {\n    return a + b;\n}\n\npublic static void main(String[] args) {\n    // Entry point\n}",
                "loops": "for (int i = 0; i < 5; i++) {\n    System.out.println(i);\n}\n\nwhile (x < 10) {\n    x++;\n}",
                "conditions": "if (x > 10) {\n    System.out.println(\"Greater\");\n} else if (x == 10) {\n    System.out.println(\"Equal\");\n} else {\n    System.out.println(\"Less\");\n}",
                "data_structures": "ArrayList<Integer> list = new ArrayList<>();\nHashMap<String, Integer> map = new HashMap<>();\nHashSet<String> set = new HashSet<>();",
                "classes": "public class Person {\n    private String name;\n    \n    public Person(String name) {\n        this.name = name;\n    }\n    \n    public String greet() {\n        return \"Hi, I am \" + name;\n    }\n}",
            },
            
            "cpp": {
                "name": "C++",
                "paradigm": ["Object-Oriented", "Procedural", "Generic"],
                "use_cases": ["Game Development", "System Programming", "Performance-Critical Apps"],
                "hello_world": '#include <iostream>\nint main() {\n    std::cout << "Hello, World!" << std::endl;\n    return 0;\n}',
                "variables": "int x = 10;\nstd::string name = \"C++\";\ndouble pi = 3.14;\nauto y = 20; // Type inference",
                "functions": "int add(int a, int b) {\n    return a + b;\n}\n\n// Template function\ntemplate<typename T>\nT max(T a, T b) {\n    return (a > b) ? a : b;\n}",
                "loops": "for (int i = 0; i < 5; i++) {\n    std::cout << i << std::endl;\n}\n\nfor (auto& item : vector) {\n    std::cout << item;\n}",
                "conditions": "if (x > 10) {\n    std::cout << \"Greater\";\n} else if (x == 10) {\n    std::cout << \"Equal\";\n} else {\n    std::cout << \"Less\";\n}",
                "data_structures": "#include <vector>\n#include <map>\n#include <set>\n\nstd::vector<int> vec = {1, 2, 3};\nstd::map<std::string, int> map;\nstd::set<int> set;",
                "classes": "class Person {\nprivate:\n    std::string name;\npublic:\n    Person(std::string n) : name(n) {}\n    std::string greet() {\n        return \"Hi, I am \" + name;\n    }\n};",
            },
            
            "csharp": {
                "name": "C#",
                "paradigm": ["Object-Oriented", "Functional", "Component-Oriented"],
                "use_cases": ["Windows Applications", "Game Development (Unity)", "Web (ASP.NET)"],
                "hello_world": 'using System;\nclass Program {\n    static void Main() {\n        Console.WriteLine("Hello, World!");\n    }\n}',
                "variables": "int x = 10;\nstring name = \"C#\";\ndouble pi = 3.14;\nvar y = 20; // Type inference",
                "functions": "public int Add(int a, int b) {\n    return a + b;\n}\n\n// Lambda expression\nFunc<int, int, int> add = (a, b) => a + b;",
                "loops": "for (int i = 0; i < 5; i++) {\n    Console.WriteLine(i);\n}\n\nforeach (var item in list) {\n    Console.WriteLine(item);\n}",
                "conditions": "if (x > 10) {\n    Console.WriteLine(\"Greater\");\n} else if (x == 10) {\n    Console.WriteLine(\"Equal\");\n} else {\n    Console.WriteLine(\"Less\");\n}",
                "data_structures": "List<int> list = new List<int>();\nDictionary<string, int> dict = new Dictionary<string, int>();\nHashSet<int> set = new HashSet<int>();",
                "classes": "public class Person {\n    public string Name { get; set; }\n    \n    public Person(string name) {\n        Name = name;\n    }\n    \n    public string Greet() {\n        return $\"Hi, I am {Name}\";\n    }\n}",
            },
            
            "typescript": {
                "name": "TypeScript",
                "paradigm": ["Object-Oriented", "Functional"],
                "use_cases": ["Web Development", "Frontend Frameworks", "Node.js"],
                "hello_world": 'console.log("Hello, World!");',
                "variables": "let x: number = 10;\nconst name: string = \"TypeScript\";\nlet flag: boolean = true;",
                "functions": "function greet(name: string): string {\n    return `Hello, ${name}!`;\n}\n\n// Arrow function with types\nconst add = (a: number, b: number): number => a + b;",
                "loops": "for (let i = 0; i < 5; i++) {\n    console.log(i);\n}\n\narray.forEach((item: string) => console.log(item));",
                "conditions": "if (x > 10) {\n    console.log('Greater');\n} else if (x === 10) {\n    console.log('Equal');\n} else {\n    console.log('Less');\n}",
                "data_structures": "const array: number[] = [1, 2, 3];\nconst tuple: [string, number] = ['age', 25];\nconst set: Set<number> = new Set([1, 2, 3]);",
                "classes": "class Person {\n    private name: string;\n    \n    constructor(name: string) {\n        this.name = name;\n    }\n    \n    greet(): string {\n        return `Hi, I am ${this.name}`;\n    }\n}",
            },
            
            "php": {
                "name": "PHP",
                "paradigm": ["Object-Oriented", "Procedural", "Functional"],
                "use_cases": ["Web Development", "Server-Side Scripting", "CMS"],
                "hello_world": '<?php\necho "Hello, World!";\n?>',
                "variables": "$x = 10;\n$name = \"PHP\";\n$flag = true;",
                "functions": "function greet($name) {\n    return \"Hello, $name!\";\n}\n\n// Arrow function (PHP 7.4+)\n$add = fn($a, $b) => $a + $b;",
                "loops": "for ($i = 0; $i < 5; $i++) {\n    echo $i;\n}\n\nforeach ($array as $item) {\n    echo $item;\n}",
                "conditions": "if ($x > 10) {\n    echo 'Greater';\n} elseif ($x == 10) {\n    echo 'Equal';\n} else {\n    echo 'Less';\n}",
                "data_structures": "$array = [1, 2, 3];\n$assoc = ['key' => 'value'];\n$array[] = 4; // Append",
                "classes": "class Person {\n    private $name;\n    \n    public function __construct($name) {\n        $this->name = $name;\n    }\n    \n    public function greet() {\n        return \"Hi, I am {$this->name}\";\n    }\n}",
            },
            
            "go": {
                "name": "Go (Golang)",
                "paradigm": ["Procedural", "Concurrent"],
                "use_cases": ["Cloud Services", "Distributed Systems", "Microservices"],
                "hello_world": 'package main\nimport "fmt"\n\nfunc main() {\n    fmt.Println("Hello, World!")\n}',
                "variables": "var x int = 10\nname := \"Go\" // Short declaration\nconst PI = 3.14",
                "functions": "func add(a int, b int) int {\n    return a + b\n}\n\n// Multiple return values\nfunc divide(a, b int) (int, error) {\n    if b == 0 {\n        return 0, errors.New(\"division by zero\")\n    }\n    return a / b, nil\n}",
                "loops": "for i := 0; i < 5; i++ {\n    fmt.Println(i)\n}\n\n// While-style loop\nfor x < 10 {\n    x++\n}\n\n// Infinite loop\nfor {\n    // ...\n    break\n}",
                "conditions": "if x > 10 {\n    fmt.Println(\"Greater\")\n} else if x == 10 {\n    fmt.Println(\"Equal\")\n} else {\n    fmt.Println(\"Less\")\n}",
                "data_structures": "slice := []int{1, 2, 3}\nmap := make(map[string]int)\narray := [3]int{1, 2, 3}",
                "classes": "// Go uses structs instead of classes\ntype Person struct {\n    Name string\n}\n\nfunc (p Person) Greet() string {\n    return fmt.Sprintf(\"Hi, I am %s\", p.Name)\n}",
            },
            
            "rust": {
                "name": "Rust",
                "paradigm": ["Multi-paradigm", "Functional", "Concurrent"],
                "use_cases": ["System Programming", "WebAssembly", "Performance-Critical Apps"],
                "hello_world": 'fn main() {\n    println!("Hello, World!");\n}',
                "variables": "let x = 10; // Immutable\nlet mut y = 20; // Mutable\nconst PI: f64 = 3.14;",
                "functions": "fn add(a: i32, b: i32) -> i32 {\n    a + b // No semicolon = return\n}\n\n// Closure\nlet multiply = |a, b| a * b;",
                "loops": "for i in 0..5 {\n    println!(\"{}\", i);\n}\n\nwhile x < 10 {\n    x += 1;\n}\n\nloop {\n    // Infinite loop\n    break;\n}",
                "conditions": "if x > 10 {\n    println!(\"Greater\");\n} else if x == 10 {\n    println!(\"Equal\");\n} else {\n    println!(\"Less\");\n}",
                "data_structures": "let vec: Vec<i32> = vec![1, 2, 3];\nlet mut map = HashMap::new();\nlet array = [1, 2, 3];",
                "classes": "struct Person {\n    name: String,\n}\n\nimpl Person {\n    fn new(name: String) -> Self {\n        Person { name }\n    }\n    \n    fn greet(&self) -> String {\n        format!(\"Hi, I am {}\", self.name)\n    }\n}",
            },
            
            "swift": {
                "name": "Swift",
                "paradigm": ["Object-Oriented", "Functional", "Protocol-Oriented"],
                "use_cases": ["iOS Development", "macOS Apps", "Server-Side"],
                "hello_world": 'print("Hello, World!")',
                "variables": "var x = 10 // Mutable\nlet name = \"Swift\" // Immutable\nvar optionalValue: Int? = nil",
                "functions": "func greet(name: String) -> String {\n    return \"Hello, \\(name)!\"\n}\n\n// Closure\nlet add = { (a: Int, b: Int) -> Int in\n    return a + b\n}",
                "loops": "for i in 0..<5 {\n    print(i)\n}\n\nfor item in array {\n    print(item)\n}\n\nwhile x < 10 {\n    x += 1\n}",
                "conditions": "if x > 10 {\n    print(\"Greater\")\n} else if x == 10 {\n    print(\"Equal\")\n} else {\n    print(\"Less\")\n}",
                "data_structures": "var array = [1, 2, 3]\nvar dict = [\"key\": \"value\"]\nvar set: Set = [1, 2, 3]",
                "classes": "class Person {\n    var name: String\n    \n    init(name: String) {\n        self.name = name\n    }\n    \n    func greet() -> String {\n        return \"Hi, I am \\(name)\"\n    }\n}",
            },
            
            "kotlin": {
                "name": "Kotlin",
                "paradigm": ["Object-Oriented", "Functional"],
                "use_cases": ["Android Development", "Server-Side", "Multiplatform"],
                "hello_world": 'fun main() {\n    println("Hello, World!")\n}',
                "variables": "val x = 10 // Immutable\nvar y = 20 // Mutable\nvar name: String = \"Kotlin\"",
                "functions": "fun greet(name: String): String {\n    return \"Hello, $name!\"\n}\n\n// Single-expression function\nfun add(a: Int, b: Int) = a + b",
                "loops": "for (i in 0..4) {\n    println(i)\n}\n\nfor (item in list) {\n    println(item)\n}\n\nwhile (x < 10) {\n    x++\n}",
                "conditions": "if (x > 10) {\n    println(\"Greater\")\n} else if (x == 10) {\n    println(\"Equal\")\n} else {\n    println(\"Less\")\n}",
                "data_structures": "val list = listOf(1, 2, 3)\nval mutableList = mutableListOf(1, 2, 3)\nval map = mapOf(\"key\" to \"value\")\nval set = setOf(1, 2, 3)",
                "classes": "class Person(val name: String) {\n    fun greet(): String {\n        return \"Hi, I am $name\"\n    }\n}\n\n// Data class\ndata class User(val name: String, val age: Int)",
            },
            
            "ruby": {
                "name": "Ruby",
                "paradigm": ["Object-Oriented", "Functional"],
                "use_cases": ["Web Development (Rails)", "Scripting", "Automation"],
                "hello_world": 'puts "Hello, World!"',
                "variables": "x = 10\nname = \"Ruby\"\n@instance_var = 20\n@@class_var = 30\n$global_var = 40",
                "functions": "def greet(name)\n  \"Hello, #{name}!\"\nend\n\n# Block\n[1, 2, 3].each { |n| puts n }",
                "loops": "for i in 0..4\n  puts i\nend\n\n5.times do |i|\n  puts i\nend\n\nwhile x < 10\n  x += 1\nend",
                "conditions": "if x > 10\n  puts \"Greater\"\nelsif x == 10\n  puts \"Equal\"\nelse\n  puts \"Less\"\nend",
                "data_structures": "array = [1, 2, 3]\nhash = { 'key' => 'value' }\nset = Set.new([1, 2, 3])",
                "classes": "class Person\n  attr_accessor :name\n  \n  def initialize(name)\n    @name = name\n  end\n  \n  def greet\n    \"Hi, I am #{@name}\"\n  end\nend",
            },
            
            "r": {
                "name": "R",
                "paradigm": ["Functional", "Object-Oriented"],
                "use_cases": ["Statistical Analysis", "Data Science", "Visualization"],
                "hello_world": 'print("Hello, World!")',
                "variables": "x <- 10\nname <- \"R\"\ny = 20  # Also valid",
                "functions": "greet <- function(name) {\n  paste(\"Hello,\", name)\n}\n\n# Anonymous function\nsapply(1:5, function(x) x^2)",
                "loops": "for (i in 1:5) {\n  print(i)\n}\n\nwhile (x < 10) {\n  x <- x + 1\n}",
                "conditions": "if (x > 10) {\n  print(\"Greater\")\n} else if (x == 10) {\n  print(\"Equal\")\n} else {\n  print(\"Less\")\n}",
                "data_structures": "vector <- c(1, 2, 3)\nlist <- list(name=\"John\", age=30)\nmatrix <- matrix(1:9, nrow=3)\ndata_frame <- data.frame(name=c(\"A\", \"B\"), age=c(25, 30))",
                "classes": "# S3 class\nperson <- list(name=\"John\")\nclass(person) <- \"Person\"\n\ngreet.Person <- function(obj) {\n  paste(\"Hi, I am\", obj$name)\n}",
            },
            
            "scala": {
                "name": "Scala",
                "paradigm": ["Object-Oriented", "Functional"],
                "use_cases": ["Big Data (Spark)", "Web Services", "Concurrent Apps"],
                "hello_world": 'object Main extends App {\n  println("Hello, World!")\n}',
                "variables": "val x = 10 // Immutable\nvar y = 20 // Mutable\nval name: String = \"Scala\"",
                "functions": "def greet(name: String): String = {\n  s\"Hello, $name!\"\n}\n\n// Anonymous function\nval add = (a: Int, b: Int) => a + b",
                "loops": "for (i <- 0 until 5) {\n  println(i)\n}\n\nfor (item <- list) {\n  println(item)\n}\n\nwhile (x < 10) {\n  x += 1\n}",
                "conditions": "if (x > 10) {\n  println(\"Greater\")\n} else if (x == 10) {\n  println(\"Equal\")\n} else {\n  println(\"Less\")\n}",
                "data_structures": "val list = List(1, 2, 3)\nval array = Array(1, 2, 3)\nval map = Map(\"key\" -> \"value\")\nval set = Set(1, 2, 3)",
                "classes": "class Person(val name: String) {\n  def greet(): String = {\n    s\"Hi, I am $name\"\n  }\n}\n\n// Case class\ncase class User(name: String, age: Int)",
            },
            
            "perl": {
                "name": "Perl",
                "paradigm": ["Procedural", "Object-Oriented"],
                "use_cases": ["Text Processing", "System Administration", "Web Development"],
                "hello_world": 'print "Hello, World!\\n";',
                "variables": "$scalar = 10;\n@array = (1, 2, 3);\n%hash = ('key' => 'value');",
                "functions": "sub greet {\n    my ($name) = @_;\n    return \"Hello, $name!\";\n}\n\n# Anonymous sub\nmy $add = sub { $_[0] + $_[1] };",
                "loops": "for (my $i = 0; $i < 5; $i++) {\n    print \"$i\\n\";\n}\n\nforeach my $item (@array) {\n    print \"$item\\n\";\n}\n\nwhile ($x < 10) {\n    $x++;\n}",
                "conditions": "if ($x > 10) {\n    print \"Greater\\n\";\n} elsif ($x == 10) {\n    print \"Equal\\n\";\n} else {\n    print \"Less\\n\";\n}",
                "data_structures": "@array = (1, 2, 3);\n%hash = ('name' => 'John', 'age' => 30);\npush @array, 4;",
                "classes": "package Person;\n\nsub new {\n    my ($class, $name) = @_;\n    my $self = { name => $name };\n    bless $self, $class;\n    return $self;\n}\n\nsub greet {\n    my ($self) = @_;\n    return \"Hi, I am \" . $self->{name};\n}",
            },
            
            "dart": {
                "name": "Dart",
                "paradigm": ["Object-Oriented"],
                "use_cases": ["Mobile Development (Flutter)", "Web Apps", "Server-Side"],
                "hello_world": 'void main() {\n  print("Hello, World!");\n}',
                "variables": "int x = 10;\nString name = \"Dart\";\nvar y = 20; // Type inference\ndynamic z; // Any type",
                "functions": "String greet(String name) {\n  return 'Hello, $name!';\n}\n\n// Arrow function\nint add(int a, int b) => a + b;",
                "loops": "for (int i = 0; i < 5; i++) {\n  print(i);\n}\n\nfor (var item in list) {\n  print(item);\n}\n\nwhile (x < 10) {\n  x++;\n}",
                "conditions": "if (x > 10) {\n  print('Greater');\n} else if (x == 10) {\n  print('Equal');\n} else {\n  print('Less');\n}",
                "data_structures": "List<int> list = [1, 2, 3];\nMap<String, int> map = {'key': 1};\nSet<int> set = {1, 2, 3};",
                "classes": "class Person {\n  String name;\n  \n  Person(this.name);\n  \n  String greet() {\n    return 'Hi, I am $name';\n  }\n}",
            },
            
            "lua": {
                "name": "Lua",
                "paradigm": ["Procedural", "Object-Oriented", "Functional"],
                "use_cases": ["Game Development", "Embedded Systems", "Scripting"],
                "hello_world": 'print("Hello, World!")',
                "variables": "x = 10\nlocal name = \"Lua\"\nlocal flag = true",
                "functions": "function greet(name)\n  return \"Hello, \" .. name .. \"!\"\nend\n\n-- Anonymous function\nlocal add = function(a, b)\n  return a + b\nend",
                "loops": "for i = 1, 5 do\n  print(i)\nend\n\nfor key, value in pairs(table) do\n  print(key, value)\nend\n\nwhile x < 10 do\n  x = x + 1\nend",
                "conditions": "if x > 10 then\n  print(\"Greater\")\nelseif x == 10 then\n  print(\"Equal\")\nelse\n  print(\"Less\")\nend",
                "data_structures": "array = {1, 2, 3}\ntable = {key = \"value\", age = 30}\ntable[\"name\"] = \"John\"",
                "classes": "-- Using metatables\nPerson = {}\nPerson.__index = Person\n\nfunction Person:new(name)\n  local obj = {name = name}\n  setmetatable(obj, self)\n  return obj\nend\n\nfunction Person:greet()\n  return \"Hi, I am \" .. self.name\nend",
            },
            
            "sql": {
                "name": "SQL",
                "paradigm": ["Declarative"],
                "use_cases": ["Database Management", "Data Analysis", "Backend Development"],
                "hello_world": 'SELECT \"Hello, World!\";',
                "variables": "-- Variables in stored procedures\nDECLARE @x INT = 10;\nDECLARE @name VARCHAR(50) = 'SQL';",
                "functions": "-- User-defined function\nCREATE FUNCTION Add(@a INT, @b INT)\nRETURNS INT\nAS\nBEGIN\n  RETURN @a + @b;\nEND;",
                "loops": "-- While loop\nWHILE @x < 10\nBEGIN\n  SET @x = @x + 1;\nEND;\n\n-- Cursor loop\nDECLARE cursor_name CURSOR FOR SELECT * FROM table;\nOPEN cursor_name;\nFETCH NEXT FROM cursor_name;",
                "conditions": "-- Case statement\nSELECT \n  CASE \n    WHEN age > 18 THEN 'Adult'\n    WHEN age = 18 THEN 'Just Adult'\n    ELSE 'Minor'\n  END AS category\nFROM users;",
                "data_structures": "-- Create table\nCREATE TABLE users (\n  id INT PRIMARY KEY,\n  name VARCHAR(100),\n  age INT\n);\n\n-- Insert data\nINSERT INTO users VALUES (1, 'John', 25);",
                "classes": "-- SQL doesn't have classes, but has stored procedures\nCREATE PROCEDURE GetUserInfo\n  @userId INT\nAS\nBEGIN\n  SELECT * FROM users WHERE id = @userId;\nEND;",
            },
            
            "matlab": {
                "name": "MATLAB",
                "paradigm": ["Procedural", "Object-Oriented"],
                "use_cases": ["Scientific Computing", "Engineering", "Signal Processing"],
                "hello_world": 'disp(\"Hello, World!\")',
                "variables": "x = 10;\nname = 'MATLAB';\nmatrix = [1 2 3; 4 5 6];",
                "functions": "function result = greet(name)\n  result = ['Hello, ' name];\nend\n\n% Anonymous function\nadd = @(a, b) a + b;",
                "loops": "for i = 1:5\n  disp(i);\nend\n\nfor item = array\n  disp(item);\nend\n\nwhile x < 10\n  x = x + 1;\nend",
                "conditions": "if x > 10\n  disp('Greater');\nelseif x == 10\n  disp('Equal');\nelse\n  disp('Less');\nend",
                "data_structures": "array = [1, 2, 3];\nmatrix = [1 2; 3 4];\ncell_array = {1, 'text', [1 2 3]};\nstruct.field1 = 'value';",
                "classes": "classdef Person\n  properties\n    Name\n  end\n  \n  methods\n    function obj = Person(name)\n      obj.Name = name;\n    end\n    \n    function greeting = greet(obj)\n      greeting = ['Hi, I am ' obj.Name];\n    end\n  end\nend",
            },
            
            "shell": {
                "name": "Shell (Bash)",
                "paradigm": ["Procedural"],
                "use_cases": ["System Administration", "Automation", "DevOps"],
                "hello_world": '#!/bin/bash\necho "Hello, World!"',
                "variables": "x=10\nname=\"Shell\"\nreadonly PI=3.14",
                "functions": "greet() {\n  echo \"Hello, $1!\"\n}\n\n# Call function\ngreet \"World\"",
                "loops": "for i in {1..5}; do\n  echo $i\ndone\n\nfor file in *.txt; do\n  echo $file\ndone\n\nwhile [ $x -lt 10 ]; do\n  x=$((x + 1))\ndone",
                "conditions": "if [ $x -gt 10 ]; then\n  echo \"Greater\"\nelif [ $x -eq 10 ]; then\n  echo \"Equal\"\nelse\n  echo \"Less\"\nfi",
                "data_structures": "# Arrays\narray=(1 2 3)\necho ${array[0]}\n\n# Associative arrays (Bash 4+)\ndeclare -A map\nmap[key]=\"value\"",
                "classes": "# Bash doesn't have classes, but can simulate with functions\nperson_create() {\n  local name=$1\n  echo $name\n}\n\nperson_greet() {\n  local name=$1\n  echo \"Hi, I am $name\"\n}",
            },
        }
    
    def get_language_info(self, language: str) -> Optional[Dict]:
        """Get information about a specific language"""
        return self.languages.get(language.lower())
    
    def list_languages(self) -> List[str]:
        """List all available languages"""
        return [lang["name"] for lang in self.languages.values()]
    
    def search_by_use_case(self, use_case: str) -> List[str]:
        """Find languages by use case"""
        results = []
        search_term = use_case.lower()
        
        for key, lang in self.languages.items():
            use_cases_lower = [uc.lower() for uc in lang.get("use_cases", [])]
            if any(search_term in uc for uc in use_cases_lower):
                results.append(lang["name"])
        
        return results
    
    def get_syntax_comparison(self, category: str) -> Dict[str, str]:
        """Compare syntax across all languages for a specific category"""
        comparison = {}
        
        for key, lang in self.languages.items():
            if category in lang:
                comparison[lang["name"]] = lang[category]
        
        return comparison
    
    def format_language_info(self, language: str) -> str:
        """Format language information for display"""
        info = self.get_language_info(language)
        
        if not info:
            return f"Language '{language}' not found in knowledge base."
        
        output = f"\n{'='*60}\n"
        output += f"📚 {info['name']} Programming Language\n"
        output += f"{'='*60}\n\n"
        
        output += f"🔹 Paradigm: {', '.join(info['paradigm'])}\n"
        output += f"🔹 Use Cases: {', '.join(info['use_cases'])}\n\n"
        
        categories = [
            ("Hello World", "hello_world"),
            ("Variables", "variables"),
            ("Functions", "functions"),
            ("Loops", "loops"),
            ("Conditions", "conditions"),
            ("Data Structures", "data_structures"),
            ("Classes", "classes"),
        ]
        
        for title, key in categories:
            if key in info:
                output += f"▪️ {title}:\n```\n{info[key]}\n```\n\n"
        
        return output


# Global knowledge base instance
programming_kb = ProgrammingKnowledge()


# Example usage
if __name__ == "__main__":
    kb = ProgrammingKnowledge()
    
    print("🌍 Top 20 Programming Languages Knowledge Base")
    print("=" * 60)
    print("\nAvailable Languages:")
    for lang in kb.list_languages():
        print(f"  • {lang}")
    
    print("\n" + "=" * 60)
    print("\n📊 Example: Languages for Web Development")
    web_langs = kb.search_by_use_case("web")
    for lang in web_langs:
        print(f"  • {lang}")
    
    print("\n" + "=" * 60)
    print("\n🔍 Example: Python Syntax Guide")
    print(kb.format_language_info("python"))
