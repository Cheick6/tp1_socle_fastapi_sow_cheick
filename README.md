# tp1_socle_fastapi_sow_cheick
4.2

get users/1
- 1: oui ela route est executée
- 2: la valeur retournée est {"id"=1}

get users/toto
- 1: valeur retournée : {"detail":[{"type":"int_parsing","loc":["path","user_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"toto"}]}
- 2: le paramètre concerné est toto
- 3: le type attendu est un int

4.3
- 1: Le paramètre n'est pas obligatoire
- 2: la valeur acceptée est 3 ou "alice"car même si c'est un int à la base elle est renvoyée ebn string

5.2
- 1: Nous avons définis 2 moddèles car usermodel sert pour la persistance et usermodel sert pour la communication.
- 2: Il n'apparait pas car il n'en a pas besoin, ici c'est les informations que l'on communique 
- 3: il est attribué....(à compléter)
