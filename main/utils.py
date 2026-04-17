

#for the media images that we will be receiving
def blog_directory_path(instance, filename):
    return 'blog_pics/user_{0}-post_image-{1}'.format(instance.user, filename)