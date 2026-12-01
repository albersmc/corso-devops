# corso-devops

Progetto di partenza del laboratorio (UFC 6 - Cloud DevOps: CI/CD).

Contiene una piccola app Flask con i suoi test.

- `app.py`: applicazione (legge SALUTO, LOG_LEVEL e LOG_FILE dall'ambiente)
- `test_app.py`: test con pytest
- `requirements.txt`: librerie con versioni fissate
- `docker_esempio.yml`: playbook Ansible di prova, scrive solo il file `ciao.txt` (non usa Docker)
- `.gitignore`, `.dockerignore`: file da escludere da Git e dall'immagine Docker

Da scrivere durante il laboratorio (nella cartella principale, accanto ad `app.py`):
- `Dockerfile` (senza estensione): la ricetta dell'immagine, si usa con `docker build`
- `docker.yml`: playbook Ansible che costruisce l'immagine e avvia il container, si usa con `ansible-playbook docker.yml`

La cartella `soluzione/` contiene i due file corretti: da usare solo per confrontare.
