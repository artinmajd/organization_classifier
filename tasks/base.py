from .name_task import org_type_identification_by_name
from .url_task import org_type_identification_by_url


class ProjectTasks:
    @staticmethod
    def org_type_identification_by_name(agent, org_name,country, output_setter=None):
        return org_type_identification_by_name(agent, org_name,country, output_setter)

    @staticmethod
    def org_type_identification_by_url(agent, org_url, output_setter=None):
        return org_type_identification_by_url(agent, org_url, output_setter)
