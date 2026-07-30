from pathlib import Path
from git import Repo


class GitServices:
  
  def __init__(self, id: str = "."):
    self.repo: Repo = Repo(id)  
  
  def openRepo(self) -> Repo: #type:ignore
    return self.repo #type:ignore
  
  # def getActiveBranchName(self) -> str:
    # return self.repo.active
    
  def getBranches(self) -> any:
    return self.repo.branches
      
gitServices: GitServices = GitServices()
repo: Repo = gitServices.openRepo()
print(gitServices.getBranches())