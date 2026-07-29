from sys import argv


class CliServices:
  
  # def __init__(self):
  #   self.
  
  def analyze(self, arguments: list[str]):
    print("analyzing the local repo with ", arguments)
  
cli_servicies: CliServices = CliServices()
# cli_servicies.analyze()

# if __name__ == "__main__":
#   print(argv)