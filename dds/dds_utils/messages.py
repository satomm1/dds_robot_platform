from dataclasses import dataclass

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.annotations import appendable
from cyclonedds.idl.types import sequence


@dataclass
class Heartbeat(IdlStruct):
    """
    Represents a heartbeat message from an agent.

    Attributes:
        agent_id (int): The ID of the agent sending the heartbeat.
        timestamp (int): The timestamp of the heartbeat message.
        agent_type (str): The type of the agent sending the heartbeat.
        ip_address (str): The IP address of the agent.
        location_valid (bool): Indicates if the agent's location is valid.
        x (float): The x-coordinate of the agent's location.
        y (float): The y-coordinate of the agent's location.
        theta (float): The orientation of the agent.
        topics (sequence[str]): A sequence of topics the agent is publishing to.
        mcu_connected (bool): True when the robot MCU handshake is complete.
            Do not use location_valid alone to infer MCU power; gate
            position_init on mcu_connected instead.
    """
    agent_id: int
    timestamp: int
    agent_type: str
    ip_address: str
    location_valid: bool
    x: float
    y: float
    theta: float
    topics: sequence[str]
    mcu_connected: bool


@dataclass
class EntryExit(IdlStruct):
    agent_id: int
    agent_type: str
    action: str
    ip_address: str
    timestamp: int


@dataclass
class Initialization(IdlStruct):
    """
    Represents the initialization parameters for the agent entry/exit system.

    Attributes:
        target_agent (int): The ID of the target agent.
        agents (str): A json dict of all the agents that the sending_agent is aware of.
        known_points (str):
    """
    target_agent: int
    sending_agent: int
    agents: str
    known_points: str


@dataclass
class DataMessage(IdlStruct):
    message_type: str
    sending_agent: int
    timestamp: int
    data: str


@dataclass
@appendable
class Location(IdlStruct):
    """
    Represents the location of an agent.

    Must match the robot fleet's (mattbot_dds) definition exactly. The struct is
    appendable: only ever add new fields at the end; never reorder, rename or remove.

    Attributes:
        agent_id (int): The ID of the agent.
        timestamp (float): Unix time in seconds (fractional OK) when the pose was captured.
        x (float): The x-coordinate of the agent (reference map frame).
        y (float): The y-coordinate of the agent.
        theta (float): The orientation of the agent.
        static (bool): True for agents that do not move.
        v (float): Forward speed from wheel odometry, m/s, body frame.
        w (float): Yaw rate from wheel odometry, rad/s, body frame.
    """
    agent_id: int
    timestamp: float
    x: float
    y: float
    theta: float
    static: bool
    v: float = 0.0
    w: float = 0.0


@dataclass
class ImageMessage(IdlStruct):
    """
    Represents an image message.

    Attributes:
        agent_id (int): The ID of the agent sending the image.
        timestamp (float): Unix time in seconds (fractional OK) when the frame was captured.
        data (bytes): The image data in bytes.
        width (int): The width of the image.
        height (int): The height of the image.
        encoding (str): The encoding format of the image.
    """
    agent_id: int
    timestamp: float
    data: sequence[int]  # Using sequence for byte array
    width: int
    height: int
    encoding: str
