# import vrplib


class Problem:
    def __init__(self, name: str = "") -> None:
        self.problem_name: str = name

    def show(self) -> None:
        raise NotImplementedError(
            f"Show method is int implemented in {self.__class__}."
        )

    def __str__(self) -> str:
        raise NotImplementedError(f"Show is not implemented in {self.__class__}.")


class VRPProblem(Problem):
    def __init__(
        self,
        name: str,
        dimension: int,
        adj_matrix: list[list[float]],
        depot: int = 1,
        vehicles_number: int = 1,
    ) -> None:

        if dimension <= 0:
            raise ValueError("Dimension must be greater than 0.")
        if depot < 1 or depot > dimension:
            raise ValueError("Depot index must be between 1 and dimension.")
        if vehicles_number <= 0:
            raise ValueError("Number of vehicles must be greater than 0.")
        if len(adj_matrix) != dimension:
            raise ValueError("Length of adjacency matrix must be equal to dimension.")
        for row in adj_matrix:
            if len(row) != dimension:
                raise ValueError(
                    "Each row in the adjacency matrix must "
                    "have a length equal to the dimension."
                )

        self.dimension: int = dimension
        self.adj_matrix: list[list[float]] = adj_matrix
        self.depot: int = depot
        self.vehicles_number: int = vehicles_number

        super().__init__(name)


class VRT(VRPProblem):
    def __init__(
        self,
        name: str,
        dimension: int,
        adj_matrix: list[list[float]],
        depot: int = 1,
        vehicles_number: int = 1,
    ) -> None:
        super().__init__(name, dimension, adj_matrix, depot, vehicles_number)


class VRPTW(VRPProblem):
    def __init__(
        self,
        name: str,
        dimension: int,
        adj_matrix: list[list[float]],
        time_windows: list[tuple[float, float]],
        depot: int = 1,
        vehicles_number: int = 1,
    ) -> None:
        super().__init__(name, dimension, adj_matrix, depot, vehicles_number)

        self.time_windows: list[tuple[float, float]] = time_windows


class CVRP(VRPProblem):
    def __init__(
        self,
        name: str,
        dimension: int,
        demands: list[int],
        adj_matrix: list[list[float]],
        capacity: int,
        depot: int = 1,
        vehicles_number: int = 1,
    ) -> None:
        super().__init__(name, dimension, adj_matrix, depot, vehicles_number)
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0.")

        self.capacity: int = capacity
        self.demands: list[int] = demands


class CVRPTW(VRPTW, CVRP):
    def __init__(
        self,
        name: str,
        dimension: int,
        demands: list[int],
        adj_matrix: list[list[float]],
        time_windows: list[tuple[float, float]],
        capacity: int,
        depot: int = 1,
        vehicles_number: int = 1,
    ) -> None:
        CVRP.__init__(
            self, name, dimension, demands, adj_matrix, capacity, depot, vehicles_number
        )
        self.time_windows = time_windows


class SAT3(Problem):
    def __init__(self, name: str, clauses: list[list[int]]) -> None:
        super().__init__(name)
        self.clauses: list[list[int]] = clauses
