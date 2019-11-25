import uuid


def upload_file_path(folder_name):
    filename = uuid.uuid4().hex
    return '{0}/{1}'.format(folder_name, filename)