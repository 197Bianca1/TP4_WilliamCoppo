
from maya import cmds
from PySide6 import QtWidgets


def rename_objects(
    window,
    name,
    prefix,
    suffix,
    number,
    digits,
    replace_spaces,
    keep_unique
):

    # Recuperer les objets selectionnes dans Maya
    objects = cmds.ls(selection=True, long=True)

    # Verifier si un objet est selectionne
    if not objects:

        QtWidgets.QMessageBox.warning(
            window,
            "Erreur",
            "Aucun objet selectionne !"
        )

        return

    # Verifier si le champ du nom est vide
    name = name.strip()

    if not name:

        QtWidgets.QMessageBox.warning(
            window,
            "Erreur",
            "Veuillez entrer un nom !"
        )

        return

    # Remplacer les espaces par des underscores
    if replace_spaces:

        name = name.replace(" ", "_")
        prefix = prefix.replace(" ", "_")
        suffix = suffix.replace(" ", "_")

    # Commencer une operation Undo pour le CTRL+Z
    cmds.undoInfo(
        openChunk=True,
        chunkName="Renamer"
    )

    try:

        # Parcourir tous les objets selectionnes
        for i, obj in enumerate(objects):

            # Construire le nouveau nom
            new_name = (
                prefix +
                name +
                "_" +
                str(number + i).zfill(digits) +
                suffix
            )

            # Verifier si le nom existe deja
            if keep_unique and cmds.objExists(new_name):
                continue

            # Renommer l'objet dans Maya
            cmds.rename(obj, new_name)

    except Exception as error:

        # Afficher un message si une erreur survient
        QtWidgets.QMessageBox.warning(
            window,
            "Erreur",
            str(error)
        )

    finally:

        # Terminer l'operation Undo
        cmds.undoInfo(closeChunk=True)

   #confimer que le renommage est termine
    QtWidgets.QMessageBox.information(
        window,
        "Renommage termine",
        "Le renommage des objets selectionnes est termine !"
    )


               

                   