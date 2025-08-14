class PlotRequest(Base):
    __tablename__ = "plot_requests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    plot_reason = Column(plot_reason_enum, nullable=False)
    plot_engine = Column(graph_type_enum, nullable=False)

    axis_fields = Column(Text, nullable=True)       # JSON string with axis mappings
    data_source = Column(String(100), nullable=True)
    config = Column(Text, nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    creator = relationship("User", foreign_keys=[user_id])

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "plot_reason": self.plot_reason,
            "plot_engine": self.plot_engine,
            "axis_fields": self.axis_fields,
            "data_source": self.data_source,
            "config": self.config,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }