import os
import fnmatch
import shutil

from conan.tools.files import copy, rmdir

def include_patterns(*patterns):
    """Factory function that can be used with copytree() ignore parameter.

    Arguments define a sequence of glob-style patterns
    that are used to specify what files to NOT ignore.
    Creates and returns a function that determines this for each directory
    in the file hierarchy rooted at the source directory when used with
    shutil.copytree().
    """
    def _ignore_patterns(path, names):
        keep = {name for pattern in patterns
                for name in fnmatch.filter(names, pattern)}
        ignore = {name for name in names
                  if name not in keep and not os.path.isdir(os.path.join(path, name))}
        return ignore
    return _ignore_patterns

def exclude_patterns(*patterns):
    """Factory function that can be used with copytree() ignore parameter.

    Arguments define a sequence of glob-style patterns
    that are used to specify what files to ignore.
    Creates and returns a function that determines this for each directory
    in the file hierarchy rooted at the source directory when used with
    shutil.copytree().
    """
    def _ignore_patterns(path, names):
        ignore = {name for pattern in patterns
                for name in fnmatch.filter(names, pattern)}
        return ignore
    return _ignore_patterns

def deploy(graph, output_folder, **kwargs):

    # @todo: we would like to make this configurable - for now some sensible defaults:
    exclude = ["*.a", "include*", "cmake*", "res/terminfo*"]

    output_folder = os.path.join(output_folder, "direct_deploy")
    conanfile = graph.root.conanfile
    conanfile.output.info(f"Conan relocatable pkg deployer to {output_folder}")
    # If the argument is --requires, the current conanfile is a virtual one with 1 single
    # dependency, the "reference" package. If the argument is a local path, then all direct
    # dependencies
    rmdir(graph.root.conanfile, output_folder)
    for key, dep in conanfile.dependencies.host.items():
        if dep.package_folder is None:
            print("Skip: {} - no package folder".format(key))
            continue
        print("Deploy pkg: {} from: {}".format(str(dep), dep.package_folder))
        shutil.copytree(dep.package_folder, output_folder, symlinks=True, dirs_exist_ok=True,
                        ignore=exclude_patterns(*exclude))
        try:
            dep.set_deploy_folder(output_folder)
        except:
            pass