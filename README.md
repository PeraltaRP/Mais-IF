# Mais IF

## Sobre o projeto

O **Mais IF** é uma plataforma de integração, automação e gerenciamento de serviços institucionais, destinada aos Institutos Federais de Educação, Ciência e Tecnologia, com desenvolvimento inicial direcionado ao IFMT.

O projeto busca centralizar serviços acadêmicos e administrativos, melhorar a experiência da comunidade acadêmica e contribuir para a transformação digital institucional por meio do conceito de Smart Campus.

A plataforma pretende complementar os sistemas institucionais existentes, como o SUAP, sem substituí-los.

## Objetivos

- Centralizar serviços acadêmicos e administrativos.
- Automatizar processos institucionais.
- Melhorar a comunicação com a comunidade acadêmica.
- Promover eficiência energética.
- Integrar dispositivos IoT.
- Disponibilizar serviços por meio de aplicações Web e Mobile.
- Permitir a expansão para múltiplos campi.
- Promover segurança da informação, acessibilidade e proteção de dados pessoais.

## Tecnologias

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Django | Framework backend |
| Django REST Framework | Desenvolvimento de APIs REST |
| SQLite | Banco de dados inicial |
| PostgreSQL | Banco de dados planejado para produção |
| React | Interface Web planejada |
| Flutter | Aplicação Mobile em avaliação |
| Docker | Conteinerização e implantação planejadas |
| MQTT | Comunicação com dispositivos IoT |
| ESP32 | Integração com dispositivos físicos |
| Git | Controle de versionamento |
| GitHub | Gerenciamento do código-fonte |

## Arquitetura

O projeto adota a arquitetura de **monólito modular**, permitindo a separação das funcionalidades em módulos independentes dentro de uma mesma aplicação.

```text
Aplicação Web / Mobile
          |
       API REST
          |
    Django / DRF
          |
   Módulos de negócio
          |
    Banco de dados
```

Essa abordagem busca proporcionar:

- Separação de responsabilidades.
- Baixo acoplamento.
- Alta coesão.
- Facilidade de manutenção.
- Escalabilidade.
- Reutilização de código.
- Testabilidade.

## Estrutura do projeto

Estrutura inicial e proposta de organização modular:

```text
mais-if/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── eventos/
│   ├── models/
│   │   ├── __init__.py
│   │   └── evento.py
│   ├── migrations/
│   ├── admin.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── apps.py
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

A estrutura poderá evoluir conforme a complexidade de cada módulo, incorporando diretórios específicos para services, selectors, permissions e testes.

## Módulos do sistema

### Eventos acadêmicos

- [x] Modelagem inicial de eventos.
- [x] Painel administrativo inicial.
- [x] API REST para consulta de eventos.
- [ ] Cadastro de eventos pela API — em validação.
- [ ] Gerenciamento de inscrições.
- [ ] Gerenciamento de oficinas.
- [ ] Gerenciamento de palestras.
- [ ] Credenciamento de participantes.
- [ ] Submissão de trabalhos científicos.
- [ ] Avaliação de trabalhos.
- [ ] Emissão de certificados.
- [ ] Validação de certificados.
- [ ] Relatórios de participação.

### Gestão acadêmica

- [ ] Carteirinha digital.
- [ ] Consulta de horários.
- [ ] Troca de aulas.
- [ ] Calendário acadêmico.
- [ ] Notificações.
- [ ] Comunicação institucional.
- [ ] Portal de pais e responsáveis.

### Smart Campus

- [ ] Controle de climatização.
- [ ] Monitoramento energético.
- [ ] Integração com dispositivos IoT.
- [ ] Automação de ambientes.
- [ ] Gerenciamento de sensores.
- [ ] Reserva de espaços.
- [ ] Gerenciamento de manutenção.

### Gestão institucional

- [ ] Autenticação institucional.
- [ ] Controle de usuários e permissões.
- [ ] Integração com o SUAP.
- [ ] Gerenciamento multicampi.
- [ ] Controle de acesso ao campus.
- [ ] Integração com restaurante universitário.
- [ ] Painéis gerenciais.
- [ ] Relatórios institucionais.
- [ ] Auditoria de operações.

## Instalação

### Pré-requisitos

- Python
- Git
- Pip

### Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd mais-if
```

### Criar ambiente virtual

```bash
python -m venv .venv
```

### Ativar ambiente virtual

Windows:

```bash
.venv\Scripts\activate
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### Instalar dependências

```bash
pip install -r requirements.txt
```

### Executar migrações

```bash
python manage.py migrate
```

### Criar usuário administrador

```bash
python manage.py createsuperuser
```

### Executar o servidor

```bash
python manage.py runserver
```

## Endpoints iniciais

| Método | Endpoint | Descrição |
|---|---|---|
| GET | /api/eventos/ | Listar eventos |
| POST | /api/eventos/ | Cadastrar evento |
| GET | /admin/ | Acessar painel administrativo |

Servidor de desenvolvimento:

http://127.0.0.1:8000/

Painel administrativo:

http://127.0.0.1:8000/admin/

## Segurança e privacidade

O desenvolvimento considera os princípios de Security by Design e Privacy by Design.

Entre as diretrizes previstas estão:

- Controle de acesso baseado em papéis e permissões (RBAC).
- Proteção de dados pessoais.
- Conformidade com a LGPD.
- Registro e auditoria de operações.
- Validação de entradas.
- Gerenciamento seguro de credenciais.
- Testes de segurança.
- Princípio do menor privilégio.
- Separação entre ambientes de desenvolvimento, testes e produção.

A implantação institucional dependerá de avaliação técnica, homologação e autorização dos setores responsáveis.

## Inteligência artificial no desenvolvimento

O projeto utiliza ferramentas de inteligência artificial como apoio às atividades de Engenharia de Software, incluindo:

- Levantamento de requisitos.
- Desenvolvimento de código.
- Revisão de código.
- Modelagem de sistemas.
- Documentação técnica.
- Geração de testes.
- Análise de vulnerabilidades.
- Avaliação de arquitetura.
- Desenvolvimento de interfaces.

As contribuições geradas por inteligência artificial deverão ser submetidas à revisão e validação humana.

## Qualidade de software

O projeto pretende incorporar práticas de:

- SOLID.
- Clean Code.
- DRY.
- KISS.
- Versionamento semântico.
- Testes automatizados.
- Documentação contínua.
- Integração contínua.
- Revisão de código.
- Rastreabilidade de requisitos.

## Finalidade acadêmica e científica

Além de sua finalidade tecnológica, o Mais IF poderá ser utilizado como estudo de caso nas áreas de:

- Engenharia de Software.
- Arquitetura de Software.
- Banco de Dados.
- Desenvolvimento Web e Mobile.
- Inteligência Artificial.
- Internet das Coisas.
- Segurança da Informação.
- Automação.
- Eficiência energética.
- Smart Campus.

O projeto também pretende contribuir para a produção científica, tecnológica e educacional.

## Roadmap

| Etapa | Situação |
|---|---|
| Levantamento de requisitos | Em andamento |
| Definição da arquitetura | Estrutura inicial definida |
| Configuração do Django | Concluída |
| Desenvolvimento do módulo de eventos | Em andamento |
| Autenticação e autorização | Planejada |
| Interface Web | Planejada |
| Aplicativo Mobile | Planejado |
| Integração IoT | Planejada |
| Monitoramento energético | Planejado |
| Testes de segurança | Planejados |
| Homologação institucional | Planejada |
| Registro de software no INPI | Planejado |

## Autor

**Pedro Rafael Peralta**

Professor de Informática

Instituto Federal de Educação, Ciência e Tecnologia de Mato Grosso — IFMT

## Licença

A licença de distribuição e utilização do software será definida posteriormente, observando as diretrizes institucionais e de propriedade intelectual.

## Status do projeto

🚧 **Em desenvolvimento**

O Mais IF encontra-se em fase de desenvolvimento e validação técnica, não estando homologado para utilização em ambiente institucional de produção.

---

**Mais IF — Tecnologia, integração e inovação institucional.**
