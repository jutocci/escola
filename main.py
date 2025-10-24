import sqlite3

conn = sqlite3.connect("escola.db")
cursor = conn.cursor()

cursor.executescript("""
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER
);

CREATE TABLE IF NOT EXISTS cursos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    duracao TEXT
);

CREATE TABLE IF NOT EXISTS inscricoes (
    id_aluno INTEGER,
    id_curso INTEGER,
    FOREIGN KEY (id_aluno) REFERENCES alunos(id),
    FOREIGN KEY (id_curso) REFERENCES cursos(id)
);
""")

def cadastrar_aluno():
    print("\n--- Cadastro de Aluno ---")
    nome = input("Nome do aluno: ").strip()
    idade = input("Idade: ").strip()
    if not nome or not idade.isdigit():
        print("Dados inválidos.")
        return
    cursor.execute("INSERT INTO alunos (nome, idade) VALUES (?, ?)", (nome, int(idade)))
    conn.commit()
    print("Aluno cadastrado com sucesso!\n")

def cadastrar_curso():
    print("\n--- Cadastro de Curso ---")
    nome = input("Nome do curso: ").strip()
    duracao = input("Duração: ").strip()
    if not nome or not duracao:
        print("Dados inválidos.")
        return
    cursor.execute("INSERT INTO cursos (nome, duracao) VALUES (?, ?)", (nome, duracao))
    conn.commit()
    print("Curso cadastrado com sucesso!\n")

def listar_alunos():
    print("\nLista de Alunos:")
    alunos = cursor.execute("SELECT * FROM alunos").fetchall()
    if not alunos:
        print("Nenhum aluno cadastrado.")
    else:
        for a in alunos:
            print(f"  ID {a[0]} - {a[1]} ({a[2]} anos)")

def listar_cursos():
    print("\n🎓 Lista de Cursos:")
    cursos = cursor.execute("SELECT * FROM cursos").fetchall()
    if not cursos:
        print("Nenhum curso cadastrado.")
    else:
        for c in cursos:
            print(f"  ID {c[0]} - {c[1]} ({c[2]})")

def inscrever_aluno():
    print("\n--- Nova Inscrição ---")
    listar_alunos()
    id_aluno = input("\nDigite o ID do aluno: ").strip()
    listar_cursos()
    id_curso = input("\nDigite o ID do curso: ").strip()
    if not id_aluno.isdigit() or not id_curso.isdigit():
        print("⚠️ IDs inválidos.")
        return
    cursor.execute("INSERT INTO inscricoes (id_aluno, id_curso) VALUES (?, ?)", (int(id_aluno), int(id_curso)))
    conn.commit()
    print("Inscrição registrada com sucesso!\n")

def ver_inscricoes():
    print("\nTodas as Inscrições:")
    query = """SELECT a.nome AS aluno, c.nome AS curso
               FROM inscricoes i
               JOIN alunos a ON i.id_aluno = a.id
               JOIN cursos c ON i.id_curso = c.id"""
    dados = cursor.execute(query).fetchall()
    if not dados:
        print("Nenhuma inscrição encontrada.")
    else:
        for aluno, curso in dados:
            print(f"  - {aluno} está inscrito em {curso}")

def alunos_no_curso():
    nome_curso = input("\nDigite o nome do curso: ").strip()
    query = """SELECT a.nome
               FROM alunos a
               JOIN inscricoes i ON a.id = i.id_aluno
               JOIN cursos c ON i.id_curso = c.id
               WHERE c.nome = ?"""
    alunos = cursor.execute(query, (nome_curso,)).fetchall()
    if not alunos:
        print(f"Nenhum aluno encontrado no curso '{nome_curso}'.")
    else:
        print(f"\nAlunos no curso '{nome_curso}':")
        for (nome,) in alunos:
            print(f"  - {nome}")

def exibir_menu():
    print("""
    SISTEMA ESCOLAR
    [1] Cadastrar Aluno
    [2] Cadastrar Curso
    [3] Fazer Inscrição
    [4] Ver Todas as Inscrições
    [5] Ver Alunos de um Curso
    [0] Sair
    """)

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        match opcao:
            case "1":
                cadastrar_aluno()
            case "2":
                cadastrar_curso()
            case "3":
                inscrever_aluno()
            case "4":
                ver_inscricoes()
            case "5":
                alunos_no_curso()
            case "0":
                print("Saindo!")
                break
            case _:
                print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()
    conn.close()
