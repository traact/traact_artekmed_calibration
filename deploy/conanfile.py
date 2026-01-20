# /usr/bin/python3
import os
from conan import ConanFile
from conan.tools.build import can_run

class TraactPackage(ConanFile):
    
    settings = "os"
    generators = "VirtualRunEnv"

    options = {
        "shared": [True, False]
    }

    default_options = {
        "shared": True
    }



    def requirements(self):
        self.requires("traact_base/0.0.0@traact/latest")
        self.requires("traact_core/0.0.0@traact/latest")
        self.requires("traact_spatial/0.0.0@traact/latest")
        self.requires("traact_vision/0.0.0@traact/latest")
        self.requires("traact_gui/0.0.0@traact/latest")
        self.requires("traact_component_basic/0.0.0@traact/latest")
        self.requires("traact_component_kinect_azure/0.0.0@traact/latest")
        self.requires("traact_component_cereal/0.0.0@traact/latest")
        self.requires("traact_component_aruco/0.0.0@traact/latest")
        self.requires("traact_component_pcpd_shm/0.0.0@traact/latest")
        self.requires("traact_pointcloud/0.0.0@traact/latest")
        self.requires("traact_artekmed_calibration/0.0.0@traact/latest")
        self.requires("yaml-cpp/0.7.0")
        self.requires("cpp-httplib/0.14.0", transitive_libs=True)
        self.requires("libjpeg-turbo/3.0.2", force=True)
        self.requires("cppfs/1.3.0@camposs/stable", transitive_libs=True)

    def configure(self):
        self.options['traact_core'].shared = self.options.shared
        self.options['traact_facade'].shared = self.options.shared
        self.options['traact_spatial'].shared = self.options.shared
        self.options['traact_vision'].shared = self.options.shared
