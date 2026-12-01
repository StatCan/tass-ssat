class TASSRegistryLookupError(LookupError):
    def __init__(self, *args):
        super().__init__(*args)
        self._msg = None

    @property
    def message(self):
        if not self._msg:
            self._msg = self.args[0].format(*self.args[1:])
        return self._msg
    
    def __str__(self):
        return self.message

    
class TASSCommandNotFoundError(TASSRegistryLookupError):
    def __init__(self, hook, registry, *args):
        msg = "Command: {} not found in registry: {}."
        super().__init__(msg, hook, registry, *args)


class TASSHookNotFoundError(TASSRegistryLookupError):
    def __init__(self, hook, registry, *args):
        msg = "Hook: {} not found in registry: {}."
        super().__init__(msg, hook, registry, *args)


class NoSuchTASSRegistryError(TASSRegistryLookupError):
    def __init__(self, *args):
        super().__init__(*args)
