import os
import glob


if __name__ == "__main__":
    """
    Deletes unused images in the directories uploads and removes empty directories
    """
    
    uploads_dir = "./uploads"
    
    # get a list of all markdownfiles
    md_files = set(glob.glob("**/*.md"))
    md_files.update(set(glob.glob("./*.md")))
    md_files = sorted(list(md_files))

    # get a list of all files in uploads
    upload_files = []
    for dirpath, dirnames, filenames in os.walk(uploads_dir):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            upload_files.append(filepath[2:])


    # find used upload files
    used_upload_files = set()
    for md_file in md_files:
        with open(md_file, "r") as f:
            content = f.read()

        for upload_file in upload_files:
            if upload_file in content:
                used_upload_files.add(upload_file)


    # determine unused upload files
    unused_upload_files = set(upload_files).difference(used_upload_files)
    
    # print found unused files
    for file in unused_upload_files:
        print(file)

    # remove unsued files
    for file in unused_upload_files:
        os.remove(os.path.join(".", file))

    # remove empty directories
    walk = list(os.walk(os.path.realpath(uploads_dir)))
    for path, _, _ in walk[::-1]:
        if len(os.listdir(path)) == 0:
            os.rmdir(path)
